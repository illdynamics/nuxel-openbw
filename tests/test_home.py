import json
from pathlib import Path
import runpy
import tempfile
import unittest

home = runpy.run_path("packaging/rpm/home.py")


class Home(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "registry"
        self.doc = {"schema": "nuxel.app-registry/1", "apps": [{"id": "other"}]}

    def test_lifecycle(self):
        update = home["update"]
        update(self.path, False)
        self.assertFalse(self.path.exists())
        self.path.write_text(json.dumps(self.doc))
        self.path.chmod(0o640)
        update(self.path, False)
        update(self.path, False)
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o640)
        self.assertEqual(json.loads(self.path.read_text())["apps"],
                         [{"id": "other"}, home["ENTRY"]])
        update(self.path, True)
        self.assertEqual(json.loads(self.path.read_text()), self.doc)

    def test_refuse_collision_and_unknown_schema(self):
        self.doc["apps"].append({"id": home["APP"], "package": "another"})
        for doc in (self.doc, {}):
            self.path.write_text(json.dumps(doc))
            with self.assertRaises(ValueError):
                home["update"](self.path, False)
            self.assertEqual(json.loads(self.path.read_text()), doc)
