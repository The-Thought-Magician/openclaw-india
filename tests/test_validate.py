import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import validate  # noqa: E402

EXAMPLE = ROOT / "skills" / "trains" / "in-train-ticket-read" / "SKILL.md"
EXAMPLE_TEXT = EXAMPLE.read_text(encoding="utf-8")
SCRIPT = ROOT / "tools" / "validate.py"

APPROVAL_SECTION = "## Approval\n\n" + validate.APPROVAL_RULE + "\n\n"


def edit(old, new, text=EXAMPLE_TEXT):
    assert old in text, f"test setup: {old!r} not in text"
    return text.replace(old, new, 1)


def browser_login_text(with_config=True, with_approval=True):
    text = edit('"access": "document"', '"access": "browser_login"')
    if with_config:
        text = edit(
            '"openclaw": { "emoji": "🎫" }',
            '"openclaw": { "emoji": "🎫", "requires": { "config": ["browser.enabled"] } }',
            text,
        )
    if with_approval:
        text = edit("## Privacy", APPROVAL_SECTION + "## Privacy", text)
    return text


class SkillCase(unittest.TestCase):
    def assertError(self, errors, fragment):
        self.assertTrue(
            any(fragment in error for error in errors),
            f"no error containing {fragment!r} in {errors}",
        )

    def check(self, text, fragment, **kwargs):
        self.assertError(validate.validate_text(text, **kwargs), fragment)


class ParseSkillTest(unittest.TestCase):
    def test_splits_frontmatter_and_body(self):
        front, body = validate.parse_skill(EXAMPLE_TEXT)
        self.assertEqual(front["name"], "in-train-ticket-read")
        self.assertEqual(front["metadata"]["india"]["area"], "trains")
        self.assertEqual(front["metadata"]["openclaw"]["emoji"], "🎫")
        self.assertTrue(body.lstrip().startswith("# Read a train ticket"))

    def test_trailing_commas_are_allowed(self):
        text = "---\nname: x\nmetadata:\n  {\n    \"a\": [1, 2,],\n  }\n---\nbody"
        front, body = validate.parse_skill(text)
        self.assertEqual(front["metadata"], {"a": [1, 2]})
        self.assertEqual(body, "body")

    def test_missing_opening_delimiter(self):
        with self.assertRaisesRegex(ValueError, "must start with"):
            validate.parse_skill("name: x\n---\n")

    def test_missing_closing_delimiter(self):
        with self.assertRaisesRegex(ValueError, "no closing"):
            validate.parse_skill("---\nname: x\n")

    def test_bad_metadata_json(self):
        with self.assertRaisesRegex(ValueError, "metadata is not valid JSON"):
            validate.parse_skill("---\nmetadata:\n  { oops }\n---\n")

    def test_line_without_key(self):
        with self.assertRaisesRegex(ValueError, "not 'key: value'"):
            validate.parse_skill("---\njust words\n---\n")


class ValidateTextTest(SkillCase):
    def test_example_skill_passes(self):
        errors = validate.validate_text(
            EXAMPLE_TEXT, folder_name="in-train-ticket-read", area="trains"
        )
        self.assertEqual(errors, [])

    def test_bad_frontmatter_is_reported(self):
        self.check("no frontmatter here", "must start with")

    def test_name_pattern(self):
        self.check(edit("name: in-train-ticket-read", "name: train-ticket"), "must match")
        self.check(edit("name: in-train-ticket-read", "name: in-Train"), "must match")

    def test_name_length(self):
        long_name = "in-" + "a" * 70
        self.check(edit("name: in-train-ticket-read", f"name: {long_name}"), "limit is 64")

    def test_name_must_equal_folder(self):
        self.check(EXAMPLE_TEXT, "does not match folder", folder_name="in-other")

    def test_description_missing(self):
        text = "\n".join(
            line for line in EXAMPLE_TEXT.splitlines() if not line.startswith("description:")
        )
        self.check(text, "description is missing")

    def test_description_multiline(self):
        self.check(edit("(PNR, ERS, e-ticket, boarding station).", "(PNR).\n  Second line."), "one line")

    def test_description_too_long(self):
        self.check(edit("Read an IRCTC", "Read " + "very " * 40 + "an IRCTC"), "under 160")

    def test_homepage_must_be_https(self):
        self.check(edit("homepage: https://www.irctc.co.in", "homepage: http://www.irctc.co.in"), "homepage")

    def test_homepage_trailing_punctuation(self):
        self.check(edit("homepage: https://www.irctc.co.in", "homepage: https://www.irctc.co.in:"), "trailing punctuation")

    def test_homepage_is_optional(self):
        self.assertEqual(validate.validate_text(edit("homepage: https://www.irctc.co.in\n", "")), [])

    def test_metadata_india_required(self):
        text = edit('"india":', '"other":')
        self.check(text, "metadata.india is missing")

    def test_area_must_match(self):
        self.check(EXAMPLE_TEXT, "does not match folder area", area="banking")

    def test_access_value(self):
        self.check(edit('"access": "document"', '"access": "magic"'), "access")

    def test_languages(self):
        self.check(edit('"languages": ["hi", "en", "bn", "ta", "te", "mr", "gu", "kn", "ml"]', '"languages": []'), "languages")
        self.check(edit('"hi", "en"', '"hin", "EN"'), "invalid codes")

    def test_users_non_empty(self):
        self.check(edit('"users": ["students", "salaried", "families", "elders"]', '"users": []'), "users")

    def test_evidence_url(self):
        self.check(edit('"evidence": "https://www.irctc.co.in"', '"evidence": "irctc"'), "evidence")

    def test_checked_date(self):
        self.check(edit('"2026-12-19"', '"19-12-2026"'), "checked")
        self.check(edit('"2026-12-19"', '"2026-13-40"'), "not a real date")

    def test_browser_login_example_passes(self):
        self.assertEqual(validate.validate_text(browser_login_text()), [])

    def test_browser_login_requires_browser_config(self):
        self.check(browser_login_text(with_config=False), "browser.enabled")

    def test_browser_login_requires_approval_section(self):
        self.check(browser_login_text(with_approval=False), "missing section '## Approval'")

    def test_approval_rule_must_be_verbatim(self):
        text = browser_login_text()
        text = edit("Never enter a payment PIN or UPI PIN.", "Be careful with PINs.", text)
        self.check(text, "approval rule")

    def test_missing_section(self):
        self.check(edit("## Privacy", "## Secrecy"), "missing section '## Privacy'")

    def test_sections_out_of_order(self):
        text = edit("## Reply", "## Swap").replace("## Privacy", "## Reply").replace("## Swap", "## Privacy")
        self.check(text, "out of order")

    def test_missing_title(self):
        self.check(edit("# Read a train ticket\n", ""), "no '# ' title")

    def test_sources_need_https_url(self):
        head = EXAMPLE_TEXT[: EXAMPLE_TEXT.index("## Sources")]
        self.check(head + "## Sources\n\nsee the portal\n", "https URL")

    def test_file_size_limit(self):
        text = EXAMPLE_TEXT + "\n" + "x" * 8192
        self.check(text, "bytes")


class TreeTest(SkillCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / "tests", prefix="tmp_")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def add(self, area, name, text):
        folder = self.root / "skills" / area / name
        folder.mkdir(parents=True)
        path = folder / "SKILL.md"
        path.write_text(text, encoding="utf-8")
        return path

    def test_valid_tree(self):
        path = self.add("trains", "in-train-ticket-read", EXAMPLE_TEXT)
        self.assertEqual(validate.validate_tree(self.root), {str(path): []})

    def test_folder_and_area_checked(self):
        path = self.add("banking", "in-wrong-folder", EXAMPLE_TEXT)
        errors = validate.validate_tree(self.root)[str(path)]
        self.assertError(errors, "does not match folder 'in-wrong-folder'")
        self.assertError(errors, "does not match folder area 'banking'")

    def test_duplicate_names(self):
        first = self.add("trains", "in-train-ticket-read", EXAMPLE_TEXT)
        second = self.add("trains", "in-train-ticket-copy", EXAMPLE_TEXT)
        results = validate.validate_tree(self.root)
        self.assertError(results[str(first)], "duplicate name")
        self.assertError(results[str(second)], "duplicate name")

    def test_empty_tree(self):
        self.assertEqual(validate.validate_tree(self.root), {})


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / "tests", prefix="tmp_")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def add(self, text):
        folder = self.root / "skills" / "trains" / "in-train-ticket-read"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "SKILL.md").write_text(text, encoding="utf-8")

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_exit_zero_when_valid(self):
        self.add(EXAMPLE_TEXT)
        result = self.run_cli(str(self.root))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "1 skills, 0 with errors")

    def test_exit_one_when_invalid(self):
        self.add(edit("homepage: https://www.irctc.co.in", "homepage: http://www.irctc.co.in"))
        result = self.run_cli(str(self.root))
        self.assertEqual(result.returncode, 1)
        self.assertIn("homepage must start with https://", result.stdout)
        self.assertTrue(result.stdout.strip().endswith("1 skills, 1 with errors"))

    def test_json_report(self):
        self.add(EXAMPLE_TEXT)
        result = self.run_cli("--json", str(self.root))
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(report["skills"], 1)
        self.assertEqual(report["with_errors"], 0)

    def test_skill_directory_argument(self):
        self.add(EXAMPLE_TEXT)
        folder = self.root / "skills" / "trains" / "in-train-ticket-read"
        result = self.run_cli(str(folder))
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_path(self):
        result = self.run_cli(str(self.root / "nope"))
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
