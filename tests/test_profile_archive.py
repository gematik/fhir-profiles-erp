import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

script = Path(__file__).resolve().parents[1] / "scripts/profile-tests.py"
update_archive = runpy.run_path(str(script))["update_archive"]


class ProfileArchiveTest(unittest.TestCase):
    def test_replace_page_without_duplicate_or_lost_entries(self):
        with tempfile.TemporaryDirectory(prefix="IG Prüfung ") as folder:
            archive = Path(folder) / "full-ig.zip"
            page = "site/de/negative-examples.html"
            with ZipFile(archive, "w") as z:
                z.writestr(page, "old")
                z.writestr("site/data.bin", b"\x00\xff")
                z.comment = b"IG"
            update_archive(archive, "Prüfung")
            with ZipFile(archive) as z:
                self.assertEqual(z.namelist().count(page), 1)
                self.assertEqual(z.read(page).decode(), "Prüfung")
                self.assertEqual(z.read("site/data.bin"), b"\x00\xff")
                self.assertEqual(z.comment, b"IG")

    def test_missing_page_leaves_original_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "full-ig.zip"
            with ZipFile(archive, "w") as z:
                z.writestr("site/index.html", "original")
            original = archive.read_bytes()
            with self.assertRaises(KeyError):
                update_archive(archive, "new")
            self.assertEqual(archive.read_bytes(), original)
            self.assertEqual(list(Path(folder).iterdir()), [archive])
