import json
from pathlib import Path
import socket
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from review import review_server


class ServerTests(unittest.TestCase):
    def test_idle_connection_never_blocks_read_write_or_refresh(self):
        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            row = dict(id="one", title="Test", company="Example", jd="Text", url=None)
            path = home/"candidates.jsonl"
            path.write_text(json.dumps(row)+"\n")
            with review_server(home, 0) as server:
                thread = Thread(target=server.serve_forever, daemon=True)
                thread.start()
                url = f"http://127.0.0.1:{server.server_port}"
                try:
                    with socket.create_connection(server.server_address, timeout=2) as idle:
                        idle.sendall(b"GET / HTTP/1.1\r\n")
                        with urlopen(url+"/status", timeout=2) as res:
                            self.assertEqual(json.load(res)["total"], 1)
                        req = Request(url+"/label", data=b'{"id":"one","label":"adjacent"}',
                                      headers={"Content-Type":"application/json","Origin":url})
                        with urlopen(req, timeout=2) as res:
                            self.assertTrue(json.load(res)["ok"])
                        with path.open("a") as f:
                            f.write(json.dumps(dict(row, id="two"))+"\n")
                        with urlopen(url+"/queue", timeout=2) as res:
                            result = json.load(res)
                            self.assertEqual(len(result["rows"]), 2)
                            self.assertEqual(result["labels"]["one"]["label"], "adjacent")
                        idle.sendall(b"Host: localhost\r\n\r\n")
                        self.assertIn(b"403", idle.recv(512))
                finally:
                    server.shutdown()
                    thread.join()
