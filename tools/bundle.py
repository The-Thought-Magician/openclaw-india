#!/usr/bin/env python3
"""Build one ClawHub "area bundle" skill per folder under skills/.

For skills/<area>/ this writes:
  bundles/in-<area>/SKILL.md                    index of every task in the area
  bundles/in-<area>/references/<name>.md        exact copy of skills/<area>/<name>/SKILL.md

Only the index is a SKILL.md, so OpenClaw does not find nested skills.
Run `python3 tools/bundle.py` after adding or changing a skill.
`--check` exits non-zero when bundles/ is out of date.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
BUNDLES = ROOT / "bundles"
HOMEPAGE = "https://github.com/The-Thought-Magician/openclaw-india"
MAX_DESCRIPTION = 160
MARKER = '"bundle": true'

# area folder -> (human title, topic phrase, emoji)
AREA_TITLES = {
    "civic-complaints": ("civic complaints", "municipal, utility and public-service complaints and grievance portals", "📢"),
    "credit-insurance": ("credit and insurance", "loans, CIBIL, credit cards, insurance policies and claims", "🛡️"),
    "employment-labour": ("employment and labour", "EPF, ESIC, wages, gratuity, labour rights and workplace complaints", "👷"),
    "family-elders": ("family and elders", "pensions, senior citizen help, marriage, children and family documents", "👪"),
    "farming": ("farming", "PM-Kisan, crop insurance, mandi prices, soil and farm schemes", "🌾"),
    "festivals-culture": ("festivals and culture", "festival dates, rituals, recipes, traditions and cultural events", "🪔"),
    "health-care": ("health care", "Ayushman Bharat, hospitals, health records and care schemes", "🏥"),
    "higher-education": ("higher education", "college admissions, entrance exams, scholarships and degree documents", "🎓"),
    "housing-property": ("housing and property", "property records, registration, rent, RERA and home loans", "🏠"),
    "identity-docs": ("identity documents", "Aadhaar, PAN, passport, voter ID, driving licence and DigiLocker", "🪪"),
    "income-tax": ("income tax", "ITR filing, TDS, Form 26AS, refunds and tax notices", "🧾"),
    "investments": ("investments", "mutual funds, shares, bonds, PPF, NPS and savings schemes", "📈"),
    "jobs-careers": ("jobs and careers", "job search, resumes, government jobs, skills and apprenticeships", "💼"),
    "language-access": ("language access", "translation, reading official documents and help in Indian languages", "🗣️"),
    "legal-police": ("legal and police", "FIR, legal aid, courts, consumer cases and police services", "⚖️"),
    "local-environment": ("local environment", "air quality, water, waste, weather and local civic information", "🌳"),
    "medicines-diagnostics": ("medicines and diagnostics", "medicine prices, generics, lab tests and prescriptions", "💊"),
    "nri": ("NRIs", "NRI accounts, taxes, OCI, property, remittances and returning to India", "🌏"),
    "pilgrimage-religion": ("pilgrimage and religion", "pilgrimage bookings, temple services, darshan and yatra planning", "🛕"),
    "road-air-transport": ("roads and air travel", "flights, airports, buses, tolls, FASTag and road travel", "✈️"),
    "scams-safety": ("scams and safety", "spotting scams, cyber fraud reports, safety helplines and recovery steps", "🚨"),
    "school-education": ("school education", "school admissions, boards, results, RTE and scholarships", "🏫"),
    "shopping": ("shopping", "consumer rights, refunds, e-commerce returns, bills and product checks", "🛒"),
    "small-business": ("small business", "GST, Udyam, licences, MSME schemes, invoices and compliance", "🏪"),
    "state-ap-telangana": ("Andhra Pradesh and Telangana", "Meebhoomi, ration e-KYC, Rythu Bharosa, NTR pensions, APSRTC and Tirumala darshan", "🏛️"),
    "state-bihar-jharkhand": ("Bihar and Jharkhand", "Bihar jamabandi, dakhil-kharij, BSEB, BPSC, Jharkhand JAC, JBVNL bills and land records", "🏛️"),
    "state-delhi-punjab-haryana": ("Delhi, Punjab and Haryana", "Delhi Jal Board and AQI rules, Punjab certificates, Haryana Parivar Pehchan and jamabandi", "🏛️"),
    "state-gujarat": ("Gujarat", "7/12 and 8A records, e-challan, GSEB results, i-Khedut, GSRTC and certificates", "🏛️"),
    "state-karnataka": ("Karnataka", "Bhoomi RTC, Gruha Lakshmi, Gruha Jyothi, Anna Bhagya, ESCOM bills and e-khata", "🏛️"),
    "state-kerala": ("Kerala", "Akshaya centres, e-District certificates, KEAM, Karunya, land maps and lottery results", "🏛️"),
    "state-maharashtra": ("Maharashtra", "7/12 and ferfar, Aaple Sarkar, Mahavitaran bills, caste certificates and registration", "🏛️"),
    "state-mp-chhattisgarh": ("Madhya Pradesh and Chhattisgarh", "Bhuiyan land records, CSPDCL bills, paddy payments, Mahtari Vandan and certificates", "🏛️"),
    "state-rajasthan": ("Rajasthan", "e-Mitra, Bhu Naksha, bijli bills, RBSE results, Chiranjeevi and certificates", "🏛️"),
    "state-tamil-nadu": ("Tamil Nadu", "EB bills, e-Sevai, patta and FMB sketches, Magalir Urimai Thogai and certificates", "🏛️"),
    "state-up": ("Uttar Pradesh", "UPPCL bills, e-District certificates, IGRS Jansunwai, cane slips, FIR and circle rates", "🏛️"),
    "state-west-bengal-odisha": ("West Bengal and Odisha", "Lakshmir Bhandar, Duare Sarkar, Swasthya Sathi, Bhulekh, KALIA and cyclone alerts", "🏛️"),
    "telecom": ("telecom", "mobile and broadband plans, SIM, porting, TRAI and telecom complaints", "📱"),
    "trains": ("trains", "PNR, booking, cancellation, refunds and complaints", "🚆"),
    "upi-payments": ("UPI and payments", "UPI, bank transfers, cards, failed payments and payment disputes", "💸"),
    "utilities": ("utilities", "electricity, water, gas and municipal bills, connections and complaints", "💡"),
    "vehicles": ("vehicles", "RC, driving licence, challans, insurance, PUC and vehicle transfers", "🚗"),
    "welfare-schemes": ("welfare schemes", "government schemes, eligibility, applications and benefit status", "🤝"),
}


def areas():
    """Area folder names under skills/, failing if any is missing from AREA_TITLES."""
    found = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    missing = [a for a in found if a not in AREA_TITLES]
    if missing:
        raise SystemExit(f"bundle: areas missing from AREA_TITLES: {', '.join(missing)}")
    return found


def _task(path):
    """Return (name, title, description, raw bytes) for one skill file."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    front, body = validate.parse_skill(text)
    title = next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), None)
    if not title or not front.get("description"):
        raise SystemExit(f"bundle: {path} needs a '# ' title and a description")
    return path.parent.name, title, front["description"], raw


def description(area, count):
    title, topics, _ = AREA_TITLES[area]
    text = f"India {title}: {count} step-by-step guides for {topics}."
    if len(text) >= MAX_DESCRIPTION:
        raise SystemExit(f"bundle: description for {area} is {len(text)} chars, must be under {MAX_DESCRIPTION}")
    return text


def index_text(area, tasks):
    title, _, emoji = AREA_TITLES[area]
    metadata = (
        "{\n"
        f'    "openclaw": {{ "emoji": {json.dumps(emoji, ensure_ascii=False)} }},\n'
        '    "india":\n'
        "      {\n"
        f'        "area": "{area}",\n'
        f"        {MARKER},\n"
        f'        "count": {len(tasks)},\n'
        "      },\n"
        "  }"
    )
    first = tasks[0][0]
    lines = [
        "---",
        f"name: in-{area}",
        f"description: {description(area, len(tasks))}",
        f"homepage: {HOMEPAGE}",
        "metadata:",
        f"  {metadata}",
        "---",
        "",
        f"# India {title}",
        "",
        "## How to use",
        "",
        "1. Find the task below that matches the user's request.",
        f"2. Read its file with `skills_read` using `relativePath`, for example `references/{first}.md`.",
        "   If `skills_read` cannot open companion files, read the file next to this SKILL.md with the file tool.",
        "3. Follow that file exactly, including its Approval and Privacy sections.",
        "   Never quote fees, charges or deadlines from memory, only from the official source the file names.",
        "",
        "## Approval",
        "",
        validate.APPROVAL_RULE,
        "",
        "## Tasks",
        "",
    ]
    for name, task_title, desc, _ in tasks:
        lines.append(f"- {task_title}: {desc} File: `references/{name}.md`")
    return "\n".join(lines) + "\n"


def build_area(area):
    """Return {relative path under bundles/: bytes} for one area."""
    tasks = sorted(_task(p) for p in (SKILLS / area).glob("*/SKILL.md"))
    if not tasks:
        raise SystemExit(f"bundle: no skills in {area}")
    root = f"in-{area}"
    files = {f"{root}/SKILL.md": index_text(area, tasks).encode("utf-8")}
    for name, _, _, raw in tasks:
        files[f"{root}/references/{name}.md"] = raw
    return files


def _managed(folder, known):
    """True for in-* folders this tool made: a known area name or a bundle marker."""
    if not folder.is_dir() or not folder.name.startswith("in-"):
        return False
    if folder.name in known:
        return True
    index = folder / "SKILL.md"
    return index.is_file() and MARKER in index.read_text(encoding="utf-8", errors="replace")


def expected(selected):
    files = {}
    for area in selected:
        files.update(build_area(area))
    return files


def existing(selected, all_areas):
    """Files on disk in the managed folders (only the selected ones when --area is used)."""
    known = {f"in-{a}" for a in all_areas}
    wanted = {f"in-{a}" for a in selected}
    found = {}
    if BUNDLES.is_dir():
        for folder in sorted(BUNDLES.iterdir()):
            if not _managed(folder, known):
                continue
            if len(selected) != len(all_areas) and folder.name not in wanted:
                continue
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    found[path.relative_to(BUNDLES).as_posix()] = path.read_bytes()
    return found


def write(selected, all_areas):
    known = {f"in-{a}" for a in all_areas}
    wanted = {f"in-{a}" for a in selected}
    full = len(selected) == len(all_areas)
    if BUNDLES.is_dir():
        for folder in sorted(BUNDLES.iterdir()):
            if _managed(folder, known) and (full or folder.name in wanted):
                shutil.rmtree(folder)
    files = expected(selected)
    for rel, data in files.items():
        target = BUNDLES / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return len(files)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build ClawHub area bundles from skills/.")
    parser.add_argument("--check", action="store_true", help="exit 1 if bundles/ is out of date")
    parser.add_argument("--area", action="append", help="build or check one area (repeatable)")
    args = parser.parse_args(argv)

    all_areas = areas()
    selected = sorted(set(args.area)) if args.area else all_areas
    unknown = [a for a in selected if a not in all_areas]
    if unknown:
        raise SystemExit(f"bundle: unknown area: {', '.join(unknown)}")

    if args.check:
        want, have = expected(selected), existing(selected, all_areas)
        bad = sorted(k for k in set(want) | set(have) if want.get(k) != have.get(k))
        if bad:
            print(f"bundles/ is out of date ({len(bad)} files differ); run python3 tools/bundle.py")
            for rel in bad[:20]:
                print(f"  {rel}")
            return 1
        print(f"bundles/ is up to date ({len(selected)} bundles, {len(want)} files)")
        return 0

    count = write(selected, all_areas)
    print(f"wrote {len(selected)} bundles, {count} files, to {BUNDLES.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
