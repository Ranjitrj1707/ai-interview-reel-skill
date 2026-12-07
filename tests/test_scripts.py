import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)],
                          capture_output=True, text=True)


class ScriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        cls.clip = cls.dir / "clip.mp4"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y",
             "-f", "lavfi", "-i", "testsrc=s=360x640:d=2",
             "-f", "lavfi", "-i", "sine=d=2", "-shortest", str(cls.clip)], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_contact_sheet(self):
        out = self.dir / "sheet.png"
        result = run("contact_sheet.py", self.clip, "-o", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertGreater(out.stat().st_size, 0)

    def test_export_size(self):
        out = self.dir / "final.mp4"
        result = run("export_reel.py", self.clip, out)
        self.assertEqual(result.returncode, 0, result.stderr)
        size = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v",
             "-show_entries", "stream=width,height", "-of", "csv=p=0", str(out)], text=True)
        self.assertEqual(size.strip(), "1080,1920")

    def test_missing_file(self):
        self.assertNotEqual(run("contact_sheet.py", self.dir / "none.mp4").returncode, 0)

    def test_refuses_to_overwrite_source(self):
        self.assertNotEqual(run("export_reel.py", self.clip, self.clip).returncode, 0)


if __name__ == "__main__":
    unittest.main()
