from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import job_groups as g


def sample(source, key, title, text, company="studio", official=False):
    job = dict(source=source, title=title, external_id=key,
               source_type="company" if official else "aggregator")
    ev = g.evidence(dict(slug=company), "freehire", job, text)
    return company, dict(company=company, id=key, evidence=ev), key.encode()


class Reposts(unittest.TestCase):
    title = "AI Research Engineer 4 - AI for Member Systems"
    core = "About the role " + " ".join(f"task{n}" for n in range(230))
    def test_reposts_from_two_sites_and_original(self):
        a = sample("first","a",self.title,"Who we are. "+self.core+" Equal employment opportunity text")
        b = sample("second","b",self.title+" (AIMS)",self.core+" Compensation and benefits more")
        self.assertEqual(g.share_requests({"jobs":[a,b]}),1)
        rows=[a,b,sample("board","c",self.title,"Introduction "+self.core,official=True)]
        self.assertEqual(g.share_requests({"jobs":rows}),2)
        self.assertEqual({row[2] for row in rows},{b"c"})

    def test_no_shortcuts(self):
        base=sample("first","a",self.title,"Introduction "+self.core)
        for other in [
            sample("second","b",self.title.replace("4","5"),self.core),
            sample("second","b",self.title+" (GPU)",self.core),
            sample("first","b",self.title,self.core),
            sample("second","b",self.title,self.core,company="other"),
            sample("second","b",self.title,"About the role "+self.core[:280]),
            sample("second","b",self.title,self.core.replace("task","unrelated")),
        ]:
            self.assertEqual(g.share_requests({"jobs":[base,other]}),0)
        self.assertFalse(g.similar({"a"},{"a"}))

    def test_distinct_official_roles_cannot_be_bridged_by_a_repost(self):
        rows=[sample("official",str(n),self.title,str(n)+" "+self.core,official=True)
              for n in range(2)]
        rows.append(sample("third","3",self.title,self.core))
        self.assertEqual(g.share_requests({"jobs":rows}),0)

    def test_netflix_ats_prefix(self):
        direct = g.evidence({"slug":"netflix"}, "eightfold", {"id":"123","title":"Engineer"}, "full")
        mirror = sample("eightfold", "explore.jobs.netflix.net/netflix.com:123",
                        "Engineer", "short", company="netflix", official=True)
        self.assertEqual(direct[0][0], mirror[1]["evidence"][0][0])
