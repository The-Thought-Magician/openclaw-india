#!/usr/bin/env python3
"""Validate OpenClaw India skills against docs/SKILL_STYLE.md."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^in-[a-z0-9]+(-[a-z0-9]+)*$")
LANG_RE = re.compile(r"^[a-z]{2}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https?://\S+$")
HTTPS_URL_RE = re.compile(r"https://[^\s<>)\]]+")
KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$")
TRAILING_COMMA_RE = re.compile(r",(\s*[}\]])")

MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 160
MAX_FILE_BYTES = 8192

ACCESS_VALUES = ("document", "public_page", "browser_login", "guide")

SECTIONS_BEFORE_APPROVAL = ("When to use", "What you need", "Steps")
SECTIONS_AFTER_APPROVAL = ("Privacy", "Reply", "Sources")

APPROVAL_RULE = (
    "Before pressing any button that submits, books, pays, files, cancels or "
    "sends, show the user exactly what will be submitted and wait for an "
    "explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user "
    "to type any OTP or captcha themselves, or to send it in chat for this "
    "one use."
)


def _unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_skill(text):
    """Split a SKILL.md into (frontmatter dict, body string)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("file must start with a '---' frontmatter line")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("frontmatter has no closing '---' line")

    entries = []
    for line in lines[1:end]:
        if not line.strip():
            continue
        if line[0] in " \t":
            if not entries:
                raise ValueError(f"indented line before any key: {line.strip()!r}")
            entries[-1][1].append(line)
            continue
        match = KEY_RE.match(line)
        if not match:
            raise ValueError(f"frontmatter line is not 'key: value': {line!r}")
        entries.append((match.group(1), [], match.group(2) or ""))

    front = {}
    for key, block, inline in entries:
        if key in front:
            raise ValueError(f"duplicate frontmatter key: {key}")
        if key == "metadata":
            front[key] = _parse_metadata(inline, block)
        else:
            parts = [inline] + [part.strip() for part in block]
            front[key] = _unquote("\n".join(p for p in parts if p).strip())
    body = "\n".join(lines[end + 1 :])
    return front, body


def _parse_metadata(inline, block):
    raw = "\n".join([inline] + block).strip()
    if not raw:
        raise ValueError("metadata block is empty")
    cleaned = TRAILING_COMMA_RE.sub(r"\1", raw)
    try:
        value = json.loads(cleaned)
    except json.JSONDecodeError as error:
        raise ValueError(f"metadata is not valid JSON: {error}") from error
    if not isinstance(value, dict):
        raise ValueError("metadata must be a JSON object")
    return value


def _headings(body):
    found = []
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            found.append((2, line[3:].strip()))
        elif line.startswith("# "):
            found.append((1, line[2:].strip()))
    return found


def _sections(body):
    sections = {}
    current = None
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            current = line[3:].strip()
            sections.setdefault(current, [])
        elif not in_fence and line.startswith("# "):
            current = None
        elif current is not None:
            sections[current].append(line)
    return {name: "\n".join(lines) for name, lines in sections.items()}


def _check_frontmatter(front, folder_name, errors):
    name = front.get("name")
    if not name:
        errors.append("name is missing")
    else:
        if not NAME_RE.match(name):
            errors.append(f"name {name!r} must match {NAME_RE.pattern}")
        if len(name) > MAX_NAME_LENGTH:
            errors.append(f"name is {len(name)} characters, the limit is {MAX_NAME_LENGTH}")
        if folder_name is not None and name != folder_name:
            errors.append(f"name {name!r} does not match folder {folder_name!r}")

    description = front.get("description")
    if not description:
        errors.append("description is missing")
    else:
        if "\n" in description:
            errors.append("description must be one line")
        if len(description) >= MAX_DESCRIPTION_LENGTH:
            errors.append(
                f"description is {len(description)} characters, "
                f"it must be under {MAX_DESCRIPTION_LENGTH}"
            )

    homepage = front.get("homepage")
    if homepage and not homepage.startswith("https://"):
        errors.append("homepage must start with https://")
    elif homepage and not re.fullmatch(r"https://\S+[A-Za-z0-9/_=#-]", homepage):
        errors.append("homepage must be a bare URL with no trailing punctuation")


def _check_india(metadata, area, errors):
    """Check metadata.india; return its access value when valid."""
    india = metadata.get("india")
    if not isinstance(india, dict):
        errors.append("metadata.india is missing")
        return None

    declared_area = india.get("area")
    if not isinstance(declared_area, str) or not declared_area:
        errors.append("metadata.india.area is missing")
    elif area is not None and declared_area != area:
        errors.append(f"metadata.india.area {declared_area!r} does not match folder area {area!r}")

    access = india.get("access")
    if access not in ACCESS_VALUES:
        errors.append(
            f"metadata.india.access {access!r} must be one of {', '.join(ACCESS_VALUES)}"
        )
        access = None

    languages = india.get("languages")
    if not isinstance(languages, list) or not languages:
        errors.append("metadata.india.languages must be a non-empty list")
    else:
        bad = [x for x in languages if not (isinstance(x, str) and LANG_RE.match(x))]
        if bad:
            errors.append(f"metadata.india.languages has invalid codes: {bad}")

    users = india.get("users")
    if not isinstance(users, list) or not users:
        errors.append("metadata.india.users must be a non-empty list")
    elif not all(isinstance(x, str) and x for x in users):
        errors.append("metadata.india.users must contain non-empty strings")

    evidence = india.get("evidence")
    if not isinstance(evidence, str) or not URL_RE.match(evidence):
        errors.append("metadata.india.evidence must be an http(s) URL")

    checked = india.get("checked")
    if not isinstance(checked, str) or not DATE_RE.match(checked):
        errors.append("metadata.india.checked must be a YYYY-MM-DD date")
    else:
        try:
            datetime.date.fromisoformat(checked)
        except ValueError:
            errors.append(f"metadata.india.checked {checked!r} is not a real date")

    return access


def _requires_browser(metadata):
    openclaw = metadata.get("openclaw")
    requires = openclaw.get("requires") if isinstance(openclaw, dict) else None
    config = requires.get("config") if isinstance(requires, dict) else None
    return isinstance(config, list) and "browser.enabled" in config


def _check_body(body, access, errors):
    headings = _headings(body)
    h1 = [text for level, text in headings if level == 1]
    if not h1:
        errors.append("body has no '# ' title")
    elif len(h1) > 1:
        errors.append("body has more than one '# ' title")
    elif headings[0][0] != 1:
        errors.append("the '# ' title must come before every '## ' heading")

    needs_approval = access == "browser_login"
    expected = list(SECTIONS_BEFORE_APPROVAL)
    if needs_approval:
        expected.append("Approval")
    expected += SECTIONS_AFTER_APPROVAL
    allowed = set(expected) | {"Approval"}

    h2 = [text for level, text in headings if level == 2]
    for heading in expected:
        if heading not in h2:
            errors.append(f"missing section '## {heading}'")
    for heading in h2:
        if heading not in allowed:
            errors.append(f"unexpected section '## {heading}'")
    for heading in {h for h in h2 if h2.count(h) > 1}:
        errors.append(f"section '## {heading}' appears more than once")

    order = list(SECTIONS_BEFORE_APPROVAL) + ["Approval"] + list(SECTIONS_AFTER_APPROVAL)
    present = [h for h in h2 if h in order]
    if present != sorted(present, key=order.index):
        errors.append("sections are out of order; expected " + ", ".join(order))

    sections = _sections(body)
    if "Approval" in sections:
        approval = " ".join(sections["Approval"].split())
        if " ".join(APPROVAL_RULE.split()) not in approval:
            errors.append("## Approval must contain the approval rule from SKILL_STYLE.md word for word")
    if "Sources" in sections and not HTTPS_URL_RE.search(sections["Sources"]):
        errors.append("## Sources must list at least one https URL")


def validate_text(text, folder_name=None, area=None):
    """Return a list of error strings for one SKILL.md text; empty when valid."""
    errors = []
    size = len(text.encode("utf-8"))
    if size >= MAX_FILE_BYTES:
        errors.append(f"file is {size} bytes, it must be under {MAX_FILE_BYTES}")

    try:
        front, body = parse_skill(text)
    except ValueError as error:
        return errors + [str(error)]

    _check_frontmatter(front, folder_name, errors)

    metadata = front.get("metadata")
    access = None
    if metadata is None:
        errors.append("metadata is missing")
    else:
        access = _check_india(metadata, area, errors)
        if access == "browser_login" and not _requires_browser(metadata):
            errors.append(
                "browser_login skills need metadata.openclaw.requires.config "
                "containing 'browser.enabled'"
            )

    _check_body(body, access, errors)
    return errors


def _skill_name(text):
    try:
        name = parse_skill(text)[0].get("name")
    except ValueError:
        return None
    return name or None


def _context(path):
    """Return (folder_name, area) for a SKILL.md path."""
    folder = path.parent
    area = folder.parent
    in_pack = area.parent.name == "skills"
    return folder.name, (area.name if in_pack else None)


def _validate_files(files):
    results = {}
    names = {}
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            results[str(path)] = [f"cannot read file: {error}"]
            continue
        folder_name, area = _context(path)
        results[str(path)] = validate_text(text, folder_name, area)
        name = _skill_name(text)
        if name:
            names.setdefault(name, []).append(str(path))

    for name, paths in names.items():
        if len(paths) > 1:
            for path in paths:
                others = ", ".join(p for p in paths if p != path)
                results[path].append(f"duplicate name {name!r} also used by {others}")
    return results


def _tree_files(root):
    return sorted(Path(root).glob("skills/*/*/SKILL.md"))


def validate_tree(root):
    """Validate root/skills/<area>/<name>/SKILL.md; return {path: errors}."""
    return _validate_files(_tree_files(root))


def _collect(targets):
    files = []
    for target in targets:
        path = Path(target)
        if path.is_file():
            files.append(path)
        elif (path / "SKILL.md").is_file():
            files.append(path / "SKILL.md")
        elif path.is_dir():
            files.extend(_tree_files(path))
        else:
            raise FileNotFoundError(f"no such file or directory: {target}")
    return files


def main(argv=None):
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Validate OpenClaw India skills.")
    parser.add_argument("paths", nargs="*", help="repo root or skill directories (default: repo root)")
    parser.add_argument("--json", action="store_true", help="print a JSON report")
    args = parser.parse_args(argv)

    try:
        files = _collect(args.paths or [default_root])
    except FileNotFoundError as error:
        print(error, file=sys.stderr)
        return 2

    results = _validate_files(files)
    failing = sum(1 for errors in results.values() if errors)

    if args.json:
        report = {"skills": len(results), "with_errors": failing, "results": results}
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for path, errors in results.items():
            for error in errors:
                print(f"{path}: {error}")
        print(f"{len(results)} skills, {failing} with errors")
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
