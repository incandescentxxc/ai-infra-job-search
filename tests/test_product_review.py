import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from jev_experiment import review_flags, PRODUCT_REVIEW
from feed import record


class ProductReviewTests(unittest.TestCase):
    def test_same_team_different_deliverables(self):
        intro = "Our team runs training and inference infrastructure. " * 18
        answer = dict(choice="strong_fit", confidence=0.73)
        title = "Software Engineer, Full Stack - Ads Infra and Ranking"
        product = intro + "As a product engineering lead, you build workflows and UI."
        for t in (title, "Software Engineer", "Full-Stack Engineer"):
            self.assertIn(PRODUCT_REVIEW, review_flags(dict(title=t, description=product), answer))
        backend = intro + "You design the underlying retrieval and serving platform."
        self.assertEqual(review_flags(dict(title="Backend Engineer - Ads Infra and Ranking",
                                           description=backend), answer), [])
        self.assertIn(PRODUCT_REVIEW, review_flags(dict(title=title, description=backend), answer))

    def test_unverified_or_disputed_is_hidden(self):
        raw = dict(title="Full Stack Engineer", id="123", location="San Francisco",
                   jobUrl="https://jobs.ashbyhq.com/example/123")
        prediction = dict(answer=dict(choice="strong_fit"), review_flags=[PRODUCT_REVIEW])
        for choice, evidence, expected in [("excluded",True,"needs_review"),
                                            ("strong_fit",False,"needs_review"),
                                            ("strong_fit",True,"strong_fit")]:
            review = dict(luna=dict(choice=choice, verified=evidence, reason="test"))
            job = record(dict(slug="example"), raw, dict(source="ashby"), prediction, review)
            self.assertEqual(job["fit"], expected)
