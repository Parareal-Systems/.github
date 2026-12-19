from pathlib import Path
import tempfile
import unittest

from add import add


class AddTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)

    def page(self, name, head):
        path = self.site / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"<html><head>{head}</head><body></body></html>", encoding="utf-8")
        return path

    def test_pages_without_an_icon_get_it(self):
        page = self.page("guide/start.html", '<link rel="preload stylesheet" href="/x/vp-icons.css">')
        self.assertEqual(add(self.site, "/x/"), (1, 0))
        self.assertIn('<link rel="icon" href="/x/favicon.ico"', page.read_text())
        self.assertTrue((self.site / "favicon.ico").exists())
        self.assertEqual(add(self.site, "/x/"), (0, 1))

    def test_a_site_keeps_its_own(self):
        page = self.page("index.html", '<link href="/mine.svg" rel="icon">')
        before = page.read_text()
        self.assertEqual(add(self.site, "/x/"), (0, 1))
        self.assertEqual(page.read_text(), before)
        self.assertFalse((self.site / "favicon.ico").exists())

    def test_a_file_of_the_site_is_not_replaced(self):
        self.page("index.html", "")
        (self.site / "favicon.ico").write_text("mine")
        add(self.site, "/")
        self.assertEqual((self.site / "favicon.ico").read_text(), "mine")


if __name__ == "__main__":
    unittest.main()
