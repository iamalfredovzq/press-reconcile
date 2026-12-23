import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from press_reconcile import reconcile


class TestPress(unittest.TestCase):
    def run_rows(self, *tables):
        with TemporaryDirectory() as folder:
            paths = []
            for index, data in enumerate(tables):
                path = Path(folder) / str(index)
                path.write_text('email,status\n' + data, encoding='utf-8-sig')
                paths.append(path)
            return reconcile(paths)

    def test_merge(self):
        result = self.run_rows('A@example.org,pending', ' a@example.org ,sent')
        self.assertEqual(result['records'][0]['rows'], 2)
        self.assertEqual(result['counts']['pending'], 0)

    def test_suppression(self):
        self.assertEqual(self.run_rows('a@b.co,unsubscribed\na@b.co,bounced')['counts']['unsubscribed'], 1)

    def test_bounce(self):
        self.assertEqual(self.run_rows('a@b.co,bounced\na@b.co,sent')['counts']['bounced'], 1)

    def test_bad_email(self):
        self.assertEqual(self.run_rows('bad,pending')['invalid'][0]['line'], 2)

    def test_unknown(self):
        with self.assertRaises(ValueError):
            self.run_rows('a@b.co,other')

    def test_alias(self):
        self.assertEqual(self.run_rows('a@b.co,pending\na+tag@b.co,pending')['counts']['pending'], 2)
