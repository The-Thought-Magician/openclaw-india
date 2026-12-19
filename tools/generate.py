#!/usr/bin/env python3
"""Generate SKILL.md files from the catalog by asking a language model."""

import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from validate import validate_text
except ImportError:  # validate.py is optional until it lands
    validate_text = None

STYLE_PATH = os.path.join(ROOT, "docs", "SKILL_STYLE.md")
EXAMPLE_PATH = os.path.join(ROOT, "skills", "trains", "in-train-ticket-read", "SKILL.md")
DEFAULT_CATALOG = os.path.join(ROOT, "catalog", "catalog.json")

ACCESS_MAP = {
    "user_document": "document",
    "public_api": "public_page",
    "browser_on_user_login": "browser_login",
    "partner_api_only": "guide",
    "not_feasible": "guide",
}

LANGUAGE_CODES = {
    "hindi": "hi",
    "hinglish": "hi",
    "english": "en",
    "bengali": "bn",
    "bangla": "bn",
    "tamil": "ta",
    "telugu": "te",
    "marathi": "mr",
    "gujarati": "gu",
    "kannada": "kn",
    "malayalam": "ml",
    "odia": "or",
    "oriya": "or",
    "punjabi": "pa",
    "assamese": "as",
    "urdu": "ur",
}

MAX_NAME = 64
RETRY_STATUS = {429, 500, 502, 503, 504}
TIMEOUT = 120
RETRIES = 3


def map_access(route):
    return ACCESS_MAP.get(route, "guide")


def map_languages(languages):
    codes = []
    for item in languages or []:
        key = str(item).strip().lower()
        if re.fullmatch(r"[a-z]{2}", key):
            code = key
        else:
            code = LANGUAGE_CODES.get(key)
        if code and code not in codes:
            codes.append(code)
    return codes


def sanitise_name(skill_id):
    slug = skill_id.split(".", 1)[1] if "." in skill_id else skill_id
    slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    if slug.startswith("in-"):
        slug = slug[3:]
    return ("in-" + slug)[:MAX_NAME].rstrip("-")


def assign_names(entries):
    """Return {id: name}, unique across entries, in catalog order."""
    used = set()
    names = {}
    for entry in entries:
        base = sanitise_name(entry["id"])
        name = base
        n = 2
        while name in used:
            suffix = f"-{n}"
            name = base[: MAX_NAME - len(suffix)].rstrip("-") + suffix
            n += 1
        used.add(name)
        names[entry["id"]] = name
    return names


def strip_fence(text):
    text = text.strip()
    match = re.fullmatch(r"```[A-Za-z]*\n(.*?)\n?```", text, re.DOTALL)
    if match:
        return match.group(1).strip() + "\n"
    return text + "\n"


def read_file(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def build_prompt(entry, name, access, languages, date, style, example):
    return (
        "Write one OpenClaw SKILL.md for an India-first skills pack.\n"
        "Follow the style contract exactly.\n\n"
        "=== STYLE CONTRACT (docs/SKILL_STYLE.md) ===\n"
        f"{style}\n"
        "=== REFERENCE EXAMPLE (skills/trains/in-train-ticket-read/SKILL.md) ===\n"
        f"{example}\n"
        "=== CATALOG ENTRY ===\n"
        f"{json.dumps(entry, ensure_ascii=False, indent=2)}\n\n"
        "=== FIXED VALUES ===\n"
        f"name: {name}\n"
        f"area: {entry.get('area', '')}\n"
        f"access: {access}\n"
        f"languages: {json.dumps(languages)}\n"
        f"checked: {date}\n\n"
        "Use these fixed values in the frontmatter. "
        "Take homepage and any URL from the catalog entry; do not invent URLs. "
        "Reply with the complete SKILL.md only: no commentary, no code fence."
    )


def repair_message(errors):
    listed = "\n".join(f"- {e}" for e in errors)
    return (
        "The SKILL.md failed validation with these errors:\n"
        f"{listed}\n\n"
        "Fix them and reply with the complete corrected SKILL.md only."
    )


def post_json(url, headers, payload):
    body = json.dumps(payload).encode("utf-8")
    delay = 2.0
    for attempt in range(RETRIES + 1):
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code in RETRY_STATUS and attempt < RETRIES:
                time.sleep(delay)
                delay *= 2
                continue
            detail = err.read().decode("utf-8", "replace")[:500]
            raise RuntimeError(f"HTTP {err.code}: {detail}") from err
        except (urllib.error.URLError, TimeoutError) as err:
            if attempt < RETRIES:
                time.sleep(delay)
                delay *= 2
                continue
            raise RuntimeError(f"request failed: {err}") from err


def call_anthropic(messages):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")
    data = post_json(
        "https://api.anthropic.com/v1/messages",
        {
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        {
            "model": os.environ.get("OI_MODEL", "claude-sonnet-5-5"),
            "max_tokens": 8000,
            "messages": messages,
        },
    )
    return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")


def call_openai(messages):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    model = os.environ.get("OI_MODEL")
    if not model:
        raise RuntimeError("OI_MODEL is not set")
    base = os.environ.get("OI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    data = post_json(
        f"{base}/chat/completions",
        {"Authorization": f"Bearer {key}", "content-type": "application/json"},
        {"model": model, "messages": messages},
    )
    return data["choices"][0]["message"]["content"]


def get_model_fn():
    provider = os.environ.get("OI_PROVIDER", "anthropic").lower()
    if provider == "anthropic":
        return call_anthropic
    if provider == "openai":
        return call_openai
    raise SystemExit(f"unknown OI_PROVIDER: {provider}")


def load_catalog(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("skills", [])
    if not isinstance(data, list):
        raise SystemExit("catalog must be a list or an object with a 'skills' list")
    return data


def select_entries(entries, areas=None, only=None, limit=None):
    selected = entries
    if areas:
        selected = [e for e in selected if e.get("area") in areas]
    if only:
        selected = [e for e in selected if e.get("id") in only]
    if limit is not None:
        selected = selected[:limit]
    return selected


def generate_skill(entry, name, prompt, model_fn, validate, out_root, force):
    """Return (status, detail) where status is written, skipped or failed."""
    area = entry["area"]
    path = os.path.join(out_root, "skills", area, name, "SKILL.md")
    if os.path.exists(path) and not force:
        return "skipped", path
    try:
        messages = [{"role": "user", "content": prompt}]
        text = strip_fence(model_fn(messages))
        errors = validate(text, folder_name=name, area=area)
        if errors:
            messages += [
                {"role": "assistant", "content": text},
                {"role": "user", "content": repair_message(errors)},
            ]
            text = strip_fence(model_fn(messages))
            errors = validate(text, folder_name=name, area=area)
        if errors:
            return "failed", errors
    except Exception as err:  # one bad skill must not stop the run
        return "failed", [str(err)]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return "written", path


def run(args, model_fn=None, out_root=ROOT, out=sys.stdout):
    entries = load_catalog(args.catalog)
    names = assign_names(entries)
    selected = select_entries(entries, args.area, args.only, args.limit)
    style = read_file(STYLE_PATH)
    example = read_file(EXAMPLE_PATH)

    def prompt_for(entry):
        return build_prompt(
            entry,
            names[entry["id"]],
            map_access(entry.get("access_route")),
            map_languages(entry.get("languages")),
            args.date,
            style,
            example,
        )

    if args.dry_run:
        if selected:
            print(prompt_for(selected[0]), file=out)
        return 0

    if validate_text is None:
        raise SystemExit("tools/validate.py is missing")
    model_fn = model_fn or get_model_fn()
    workers = max(1, min(args.workers, 8))

    def work(entry):
        name = names[entry["id"]]
        status, detail = generate_skill(
            entry, name, prompt_for(entry), model_fn, validate_text, out_root, args.force
        )
        return entry["id"], name, status, detail

    counts = {"written": 0, "skipped": 0, "failed": 0}
    failures = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for skill_id, name, status, detail in pool.map(work, selected):
            counts[status] += 1
            if status == "failed":
                failures.append({"id": skill_id, "name": name, "errors": detail})
                print(f"failed  {skill_id} ({name}): {'; '.join(detail)}", file=out)
            else:
                print(f"{status:7} {skill_id} ({name})", file=out)
    print(
        f"{counts['written']} written, {counts['skipped']} skipped, {counts['failed']} failed",
        file=out,
    )
    if args.report and failures:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(failures, f, ensure_ascii=False, indent=2)
    return 1 if failures else 0


def parse_args(argv):
    p = argparse.ArgumentParser(description="Generate SKILL.md files from the catalog.")
    p.add_argument("--catalog", default=DEFAULT_CATALOG)
    p.add_argument("--area", nargs="+", action="extend")
    p.add_argument("--limit", type=int)
    p.add_argument("--only", nargs="+", action="extend")
    p.add_argument("--force", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--date")
    p.add_argument("--report")
    args = p.parse_args(argv)
    if args.date is None:
        args.date = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    elif not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        p.error("--date must be YYYY-MM-DD")
    return args


def main(argv=None):
    return run(parse_args(sys.argv[1:] if argv is None else argv))


if __name__ == "__main__":
    sys.exit(main())
