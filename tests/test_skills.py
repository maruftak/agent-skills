import pathlib, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
sys.path[:0] = [str(ROOT / "honest-cv/scripts"), str(ROOT / "job-board-scout/scripts")]
import check_cv, dorks, scout

GOOD = "Sam Lee\nsam@example.com | +44 7000 000000\nSummary\nTester.\nSkills\nLinux\nExperience\nLab work\nEducation\nBSc\n"


class CheckCv(unittest.TestCase):
    def test_clean_cv_passes(self):
        self.assertEqual(check_cv.check(GOOD)[1], [])

    def test_reports_missing_parts_and_stock_phrases(self):
        problems = " ".join(check_cv.check("passionate team player")[1])
        for word in ("email", "phone", "summary", "passionate", "team player"):
            self.assertIn(word, problems)

    def test_missing_advert_terms(self):
        self.assertEqual(check_cv.check(GOOD, "Linux Splunk Splunk")[2], ["splunk"])


class Scout(unittest.TestCase):
    def test_parse_and_filter(self):
        data = {"jobs": [{"title": "SOC Analyst", "location": {"name": "London"}, "absolute_url": "u"}]}
        row = scout.parse("greenhouse", data)[0]
        self.assertTrue(scout.matches(row, "soc", "senior", "london"))
        self.assertFalse(scout.matches(row, "soc", "analyst", None))

    def test_rejects_unsafe_board_name(self):
        self.assertIsNone(scout.fetch(("lever", "../x"))[1])


class Dorks(unittest.TestCase):
    def test_links_are_escaped_and_encoded(self):
        out = dorks.page(['<b>"x"'], ["London"])
        self.assertNotIn("<b>", out)
        self.assertEqual(out.count("<li>"), 1)


if __name__ == "__main__":
    unittest.main()
