import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import bundle  # noqa: E402
import validate  # noqa: E402

AREAS = bundle.areas()
SKILL_NAMES = {p.parent.name for p in (ROOT / "skills").glob("*/*/SKILL.md")}


class BundleTests(unittest.TestCase):
    def test_dict_covers_all_areas(self):
        self.assertEqual(sorted(bundle.AREA_TITLES), sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir()))
        self.assertEqual(len(bundle.AREA_TITLES), 42)

    def test_missing_area_fails(self):
        extra = ROOT / "skills" / "zz-test-area"
        extra.mkdir()
        try:
            with self.assertRaises(SystemExit):
                bundle.areas()
        finally:
            extra.rmdir()

    def test_checked_in_bundles_are_current(self):
        self.assertEqual(bundle.expected(AREAS), bundle.existing(AREAS, AREAS))

    def test_each_bundle(self):
        for area in AREAS:
            with self.subTest(area=area):
                files = bundle.build_area(area)
                index = files[f"in-{area}/SKILL.md"].decode("utf-8")
                front, body = validate.parse_skill(index)
                skills = sorted((ROOT / "skills" / area).glob("*/SKILL.md"))

                self.assertEqual(front["name"], f"in-{area}")
                self.assertNotIn(front["name"], SKILL_NAMES)
                self.assertLess(len(front["description"]), 160)
                self.assertIn(f"{len(skills)} step-by-step guides", front["description"])
                self.assertNotIn("requires", front["metadata"]["openclaw"])
                self.assertEqual(front["metadata"]["india"], {"area": area, "bundle": True, "count": len(skills)})
                self.assertIn(validate.APPROVAL_RULE, body)

                nested = [k for k in files if k.endswith("SKILL.md") and k != f"in-{area}/SKILL.md"]
                self.assertEqual(nested, [])
                self.assertEqual(len(files), len(skills) + 1)

                lines = [l for l in body.splitlines() if l.startswith("- ")]
                self.assertEqual(len(lines), len(skills))
                for path in skills:
                    name = path.parent.name
                    self.assertEqual(files[f"in-{area}/references/{name}.md"], path.read_bytes())
                    self.assertTrue(any(l.endswith(f"File: `references/{name}.md`") for l in lines), name)
                self.assertEqual(lines, sorted(lines, key=lambda l: l.rsplit("references/", 1)[1][:-4]))

    def test_idempotent_and_stale_cleanup(self):
        area = "trains"
        self.assertEqual(bundle.build_area(area), bundle.build_area(area))
        stale = bundle.BUNDLES / f"in-{area}" / "references" / "stale.md"
        other = bundle.BUNDLES / "in-not-ours"
        stale.write_text("x")
        other.mkdir()
        (other / "SKILL.md").write_text("---\nname: in-not-ours\n---\n")
        try:
            self.assertEqual(bundle.main(["--check", "--area", area]), 1)
            bundle.main(["--area", area])
            self.assertFalse(stale.exists())
            self.assertTrue(other.exists())
            self.assertEqual(bundle.main(["--check"]), 0)
        finally:
            stale.unlink(missing_ok=True)
            (other / "SKILL.md").unlink()
            other.rmdir()


if __name__ == "__main__":
    unittest.main()
