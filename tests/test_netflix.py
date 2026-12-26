import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import netflix
import phase2


class NetflixBoard(unittest.TestCase):
    def test_use_real_page_size_and_filter_private(self):
        pages = iter([dict(count=3, positions=[dict(id=1),dict(id=2,isPrivate=True)]),
                      dict(count=3, positions=[dict(id=3)])])
        calls = []
        def read(url):
            calls.append(url)
            return next(pages)
        with patch.object(netflix.time,"sleep"):
            self.assertEqual(netflix.positions(read),[dict(id=1),dict(id=3)])
        self.assertIn("start=2&",calls[1])

    def test_repeated_page_cannot_close_jobs(self):
        with patch.object(netflix.time,"sleep"),self.assertRaises(ValueError):
            netflix.positions(lambda url:dict(count=2,positions=[dict(id=1)]))

    def test_structured_description_and_us_only(self):
        row = dict(id=42,name="ML",locations=["London, UK","Remote, United States"])
        html = '<script type="application/ld+json">'+json.dumps(
            {"@type":"JobPosting","description":"<p>Train models</p>"})+'</script>'
        with patch.object(netflix,"page",return_value=html),patch.object(netflix.time,"sleep"):
            job=netflix.detail(row)
            self.assertEqual(job["descriptionPlain"],"Train models")
            self.assertEqual(phase2.normalize(job,"eightfold")[:3],("42","Remote, United States",True))
            self.assertIsNone(netflix.detail(dict(row,locations=["London, UK"])))

    def test_missing_details_mark_partial(self):
        rows=[dict(id=i) for i in range(10)]
        with patch.object(netflix,"positions",return_value=rows),patch.object(netflix,"detail",side_effect=rows[:9]+[None]):
            self.assertFalse(netflix.collect(None)["complete"])
