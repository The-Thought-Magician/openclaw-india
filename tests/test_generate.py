import argparse
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TESTS_DIR)
sys.path.insert(0, os.path.join(REPO, "tools"))

import generate  # noqa: E402


def entry(skill_id="trains.pnr-status", area="trains", route="public_api"):
    return {
        "id": skill_id,
        "area": area,
        "name": "PNR status",
        "task": "Check PNR",
        "example_requests": ["PNR kya hai"],
        "user_groups": ["students"],
        "languages": ["Hindi", "English"],
        "access_route": route,
        "access_detail": "https://www.indianrail.gov.in",
        "evidence": "x",
        "evidence_url": "https://example.org",
        "evidence_strength": "high",
    }


def make_args(catalog, **kw):
    base = dict(
        catalog=catalog, area=None, limit=None, only=None, force=False,
        dry_run=False, workers=2, date="2026-12-19", report=None,
    )
    base.update(kw)
    return argparse.Namespace(**base)


class MappingTests(unittest.TestCase):
    def test_access(self):
        self.assertEqual(generate.map_access("user_document"), "document")
        self.assertEqual(generate.map_access("public_api"), "public_page")
        self.assertEqual(generate.map_access("browser_on_user_login"), "browser_login")
        self.assertEqual(generate.map_access("partner_api_only"), "guide")
        self.assertEqual(generate.map_access("not_feasible"), "guide")

    def test_languages(self):
        got = generate.map_languages(["Hindi", "Hinglish", "English", "Odia", "Klingon", "ta", "Urdu"])
        self.assertEqual(got, ["hi", "en", "or", "ta", "ur"])


class NameTests(unittest.TestCase):
    def test_sanitise(self):
        self.assertEqual(generate.sanitise_name("trains.PNR_Status!"), "in-pnr-status")

    def test_max_length(self):
        name = generate.sanitise_name("a." + "x" * 100)
        self.assertEqual(len(name), 64)

    def test_unique(self):
        entries = [entry("a.same"), entry("b.same"), entry("c.same")]
        names = generate.assign_names(entries)
        self.assertEqual([names[e["id"]] for e in entries], ["in-same", "in-same-2", "in-same-3"])

    def test_unique_at_max_length(self):
        long_id = "a." + "x" * 100
        names = generate.assign_names([entry(long_id), entry("b." + "x" * 100)])
        values = list(names.values())
        self.assertEqual(len(set(values)), 2)
        self.assertTrue(all(len(v) <= 64 for v in values))


class FenceTests(unittest.TestCase):
    def test_strip(self):
        self.assertEqual(generate.strip_fence("```markdown\n---\na\n---\n```"), "---\na\n---\n")

    def test_plain(self):
        self.assertEqual(generate.strip_fence("hello\n"), "hello\n")


class GenerateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=TESTS_DIR)
        self.addCleanup(self.tmp.cleanup)
        self.catalog = os.path.join(self.tmp.name, "catalog.json")
        with open(self.catalog, "w") as f:
            json.dump({"skills": [entry()]}, f)
        self.out = os.path.join(self.tmp.name, "out")
        self.target = os.path.join(self.out, "skills", "trains", "in-pnr-status", "SKILL.md")

    def run_gen(self, model_fn, validator, **kw):
        buf = io.StringIO()
        with mock.patch.object(generate, "validate_text", validator):
            code = generate.run(make_args(self.catalog, **kw), model_fn=model_fn, out_root=self.out, out=buf)
        return code, buf.getvalue()

    def test_written_with_fence_stripped(self):
        calls = []

        def model(messages):
            calls.append(messages)
            return "```\nbody\n```"

        code, out = self.run_gen(model, lambda t, folder_name=None, area=None: [])
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 1)
        with open(self.target) as f:
            self.assertEqual(f.read(), "body\n")
        self.assertIn("1 written", out)

    def test_repair_path(self):
        replies = iter(["bad", "good"])
        seen = []

        def model(messages):
            seen.append(list(messages))
            return next(replies)

        def validator(text, folder_name=None, area=None):
            self.assertEqual((folder_name, area), ("in-pnr-status", "trains"))
            return [] if text.strip() == "good" else ["missing section"]

        code, _ = self.run_gen(model, validator)
        self.assertEqual(code, 0)
        self.assertEqual(len(seen), 2)
        self.assertIn("missing section", seen[1][-1]["content"])
        self.assertEqual(seen[1][-2]["content"], "bad\n")
        with open(self.target) as f:
            self.assertEqual(f.read(), "good\n")

    def test_failure_writes_nothing_and_reports(self):
        report = os.path.join(self.tmp.name, "report.json")
        calls = []

        def model(messages):
            calls.append(1)
            return "bad"

        code, out = self.run_gen(model, lambda t, folder_name=None, area=None: ["nope"], report=report)
        self.assertEqual(code, 1)
        self.assertEqual(len(calls), 2)
        self.assertFalse(os.path.exists(self.target))
        self.assertIn("1 failed", out)
        with open(report) as f:
            data = json.load(f)
        self.assertEqual(data[0]["id"], "trains.pnr-status")
        self.assertEqual(data[0]["errors"], ["nope"])

    def test_model_error_is_failure(self):
        def model(messages):
            raise RuntimeError("HTTP 500")

        code, out = self.run_gen(model, lambda t, folder_name=None, area=None: [])
        self.assertEqual(code, 1)
        self.assertIn("HTTP 500", out)

    def test_skip_existing_and_force(self):
        os.makedirs(os.path.dirname(self.target))
        with open(self.target, "w") as f:
            f.write("old")
        calls = []

        def model(messages):
            calls.append(1)
            return "new"

        ok = lambda t, folder_name=None, area=None: []
        code, out = self.run_gen(model, ok)
        self.assertEqual((code, calls), (0, []))
        self.assertIn("1 skipped", out)
        with open(self.target) as f:
            self.assertEqual(f.read(), "old")
        self.run_gen(model, ok, force=True)
        with open(self.target) as f:
            self.assertEqual(f.read(), "new\n")

    def test_dry_run_makes_no_call(self):
        buf = io.StringIO()
        with mock.patch.object(generate.urllib.request, "urlopen") as urlopen:
            code = generate.run(make_args(self.catalog, dry_run=True), out_root=self.out, out=buf)
        urlopen.assert_not_called()
        self.assertEqual(code, 0)
        text = buf.getvalue()
        self.assertIn("name: in-pnr-status", text)
        self.assertIn("access: public_page", text)
        self.assertIn('["hi", "en"]', text)
        self.assertIn("2026-12-19", text)
        self.assertIn("# Skill style", text)
        self.assertFalse(os.path.exists(self.target))

    def test_selection_filters(self):
        entries = [entry("trains.a"), entry("banks.b", area="banks"), entry("trains.c")]
        self.assertEqual([e["id"] for e in generate.select_entries(entries, areas=["trains"])], ["trains.a", "trains.c"])
        self.assertEqual([e["id"] for e in generate.select_entries(entries, only=["banks.b"])], ["banks.b"])
        self.assertEqual(len(generate.select_entries(entries, limit=1)), 1)

    def test_list_catalog(self):
        with open(self.catalog, "w") as f:
            json.dump([entry()], f)
        self.assertEqual(len(generate.load_catalog(self.catalog)), 1)


if __name__ == "__main__":
    unittest.main()
