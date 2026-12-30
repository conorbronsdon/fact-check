import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from extract_claims import extract  # noqa: E402


def kinds(text):
    found = extract(text)
    return set().union(*(c["kinds"] for c in found)) if found else set()


class MustFire(unittest.TestCase):
    def test_money(self):
        self.assertIn("money", kinds("The company raised $40M in its Series B."))

    def test_percent(self):
        self.assertIn("percent", kinds("Inference costs fell 80% last year."))
        self.assertIn("percent", kinds("Churn dropped 3 percentage points."))

    def test_scale_and_conjunction_stay_one_claim(self):
        found = extract("He scaled it at Acme across 42M subscribers.")
        self.assertEqual(len(found), 1)
        self.assertIn("scale", found[0]["kinds"])

    def test_date(self):
        self.assertIn("date", kinds("The model shipped on March 4, 2025."))
        self.assertIn("date", kinds("She joined in 2018 and left in early 2020."))
        self.assertIn("date", kinds("Revenue doubled in Q3 2024."))

    def test_count(self):
        self.assertIn("count", kinds("We surveyed 1,200 engineers."))
        self.assertIn("count", kinds("More than 40 companies signed on."))

    def test_superlative(self):
        self.assertIn("superlative", kinds("It is the first open model to do this."))
        self.assertIn("superlative", kinds("They are the #1 app in the category."))

    def test_attribution(self):
        self.assertIn("attribution", kinds("According to Gartner, adoption is rising."))
        self.assertIn("attribution", kinds("A recent study found that reviews slow teams down."))

    def test_quote(self):
        self.assertIn("quote", kinds('She said "we will never ship a closed model again" on stage.'))

    def test_multiplier(self):
        self.assertIn("multiplier", kinds("Throughput improved 3x after the change."))

    def test_spelled_out_percent(self):
        self.assertIn("percent", kinds("Seventy percent of developers use it."))

    def test_spelled_out_count(self):
        self.assertIn("count", kinds("WhatsApp had fifty-five engineers then."))
        self.assertIn("count", kinds("Thirteen people worked there."))
        self.assertIn("count", kinds("We asked two hundred founders."))

    def test_duration(self):
        self.assertIn("duration", kinds("She spent a decade at Google before moving on."))
        self.assertIn("duration", kinds("He spent six years at Stripe."))
        self.assertIn("duration", kinds("They ran it for 9 months."))

    def test_year_before_1900(self):
        self.assertIn("date", kinds("Ada Lovelace published her notes in 1843."))

    def test_line_numbers(self):
        found = extract("Intro line.\n\nThe round was $12M.\n")
        self.assertEqual(found[0]["line"], 3)

    def test_splits_sentences(self):
        found = extract("Opinions are cheap. Revenue grew 40% in 2024. I like it.")
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0]["sentence"].startswith("Revenue"))


    def test_initial_or_title_does_not_split_a_sentence(self):
        found = extract("Eric S. Raymond wrote it in 1999. Dr. Reyes said so.")
        self.assertEqual([c["sentence"] for c in found],
                         ["Eric S. Raymond wrote it in 1999.", "Dr. Reyes said so."])


class MustNotFire(unittest.TestCase):
    def test_small_spelled_out_numbers_are_not_counts(self):
        self.assertEqual(kinds("One of them left, and two ideas remain."), set())
        self.assertEqual(kinds("The percent sign is optional."), set())

    def test_idiomatic_periods_are_not_durations(self):
        self.assertEqual(kinds("It ships a bug a day, and one day it stops."), set())

    def test_words_containing_numbers(self):
        self.assertEqual(kinds("Tension often weighs on tenants."), set())

    def test_four_digit_number_after_a_preposition_needs_a_year(self):
        self.assertNotIn("date", kinds("The errors came from 3000 onwards."))

    def test_opinion(self):
        self.assertEqual(extract("I think this changes how teams work together."), [])

    def test_code_fence(self):
        self.assertEqual(extract("```\nprice = 40%  # 2024\n```\n"), [])

    def test_inline_code_and_urls(self):
        self.assertEqual(extract("Run `retry --max 300` and see https://example.com/2024/50-percent."), [])

    def test_list_numbering(self):
        self.assertEqual(extract("1. Open the file\n2. Save it\n## 3. Wrap up\n"), [])

    def test_front_matter(self):
        self.assertEqual(extract("---\ntitle: Top 10 in 2024\n---\nA plain sentence here.\n"), [])

    def test_version_strings(self):
        self.assertEqual(extract("Upgrade to v3.38.0 before you start."), [])

    def test_year_is_not_a_count(self):
        found = extract("The 2025 report covers the market.")
        self.assertNotIn("count", found[0]["kinds"])

    def test_short_quote(self):
        self.assertEqual(extract('Call it "done" and move on.'), [])


class CLI(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, str(ROOT / "scripts" / "extract_claims.py"), *args],
                              input=stdin, capture_output=True, text=True)

    def test_json_stdin(self):
        r = self.run_cli("--json", "-", stdin="Sales hit $5 billion in 2023.")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(len(data), 1)
        self.assertIn("money", data[0]["kinds"])
        self.assertIn("date", data[0]["kinds"])

    def test_markdown_empty(self):
        r = self.run_cli("-", stdin="Nothing checkable here at all.")
        self.assertEqual(r.returncode, 0)
        self.assertIn("No candidate claims", r.stdout)

    def test_missing_file(self):
        r = self.run_cli("does-not-exist.md")
        self.assertEqual(r.returncode, 2)

    def test_non_utf8_file_exits_2_without_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "latin1.md"
            path.write_bytes(b"Revenue grew 40% in caf\xe9 sales.\n")
            r = self.run_cli(str(path))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertTrue(r.stderr.startswith("error: 'utf-8' codec can't decode byte 0xe9"), r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_bom_file_skips_front_matter(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bom.md"
            path.write_bytes("\ufeff---\ntitle: Raised $5 million in 2024\n---\nSales hit $5 billion in 2023.\n".encode("utf-8"))
            r = self.run_cli("--json", str(path))
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual([(c["line"], c["sentence"]) for c in data],
                         [(4, "Sales hit $5 billion in 2023.")])

    def test_example_draft(self):
        r = self.run_cli("--json", str(ROOT / "examples" / "draft.md"))
        self.assertEqual(r.returncode, 0)
        self.assertGreaterEqual(len(json.loads(r.stdout)), 5)


if __name__ == "__main__":
    unittest.main()
