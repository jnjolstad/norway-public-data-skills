import os
import socket
import tempfile
import unittest
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from validate_skills import validate_skills_dir, validate_skill_file  # noqa: E402

SKILLS = os.path.join(ROOT, "skills")


class NoNetwork(unittest.TestCase):
    def setUp(self):
        self._orig = socket.socket.connect

        def guard(*a, **k):
            raise RuntimeError("nettverkskall er ikke tillatt i tester")
        socket.socket.connect = guard

    def tearDown(self):
        socket.socket.connect = self._orig


class RealSkills(NoNetwork):
    def test_all_skills_valid(self):
        report = validate_skills_dir(SKILLS)
        self.assertGreaterEqual(len(report), 4)
        for path, errs in report.items():
            self.assertEqual(errs, [], path)


class NegativeCases(NoNetwork):
    def _check(self, folder, text):
        d = tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))
        fd = os.path.join(d, folder)
        os.makedirs(fd)
        p = os.path.join(fd, "SKILL.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        return validate_skill_file(p, folder)

    def test_name_must_match_folder(self):
        errs = self._check("abc", "---\nname: xyz\ndescription: Bruk når noe\n---\n")
        self.assertTrue(any("mappenavnet" in e for e in errs))

    def test_name_lowercase_hyphen(self):
        errs = self._check("Bad_Name", "---\nname: Bad_Name\ndescription: Bruk når noe\n---\n")
        self.assertTrue(any("lowercase" in e for e in errs))

    def test_description_too_long(self):
        desc = "Bruk når " + "x" * 1024
        errs = self._check("abc", "---\nname: abc\ndescription: %s\n---\n" % desc)
        self.assertTrue(any("maks 1024" in e for e in errs))

    def test_description_needs_trigger(self):
        errs = self._check("abc", "---\nname: abc\ndescription: Dette starter feil\n---\n")
        self.assertTrue(any("utløserfrasen" in e for e in errs))

    def test_missing_frontmatter(self):
        errs = self._check("abc", "# ingen frontmatter\n")
        self.assertTrue(errs)

    def test_unclosed_frontmatter(self):
        errs = self._check("abc", "---\nname: abc\ndescription: Bruk når x\n")
        self.assertTrue(errs)

    def test_valid_minimal(self):
        self.assertEqual(
            self._check("abc", "---\nname: abc\ndescription: Use when testing\n---\nbody"), [])


if __name__ == "__main__":
    unittest.main()
