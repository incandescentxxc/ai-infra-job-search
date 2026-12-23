from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys
import subprocess
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tools"))
from review import split_for, read_rows
from review_sync import OPENSSL, pack, sync


class SyncTests(unittest.TestCase):
    def test_backfill_repeat_and_corruption(self):
        with TemporaryDirectory() as d:
            home = Path(d)
            dest = home/"published"
            cert = home/"cert.pem"
            subprocess.run([OPENSSL,"req","-x509","-newkey","rsa:2048","-nodes","-days","1",
                            "-subj","/CN=Test","-keyout",str(home/"recipient.key"),"-out",str(cert)],
                           stderr=subprocess.DEVNULL, check=True)
            fetch = lambda name: (dest/name).read_bytes()
            sample = dict(id="a"*64,jd="original description",split=split_for("original description"))
            key = next(iter(pack([sample], dest, cert)))
            self.assertNotIn(b"original description",fetch(key+".cms"))
            self.assertEqual(len(pack([sample],dest,cert)),1)
            pack([sample,dict(sample,id="b"*64)],dest,cert)
            (home/"labels.sqlite").write_bytes(b"unchanged")
            self.assertEqual(sync(home,fetch)["added"],2)
            self.assertEqual(sync(home,fetch)["added"],0)
            self.assertEqual((home/"labels.sqlite").read_bytes(),b"unchanged")
            pack([dict(sample,id="c"*64)],dest,cert)
            with self.assertRaises(ValueError):
                sync(home,lambda name:fetch(name) if name=="index.json" else b"damaged")
            self.assertEqual(len(read_rows(home/"candidates.jsonl")),2)
