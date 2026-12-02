from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import build

ROOT = Path(__file__).parent

class ShowcaseTest(unittest.TestCase):
    def test_all_starter_cards_render(self):
        with TemporaryDirectory() as folder:
            out = Path(folder)
            cards = build.generate(ROOT, out)
            page = (out / 'index.html').read_text()
            self.assertEqual(len(cards), len(list((ROOT / 'projects').glob('*.yml'))))
            self.assertEqual(page.count('class="project"'), len(cards))
            for card in cards:
                self.assertIn('https://github.com/' + card['repo'], page)
            self.assertIn('href="style.css"', page)

    def test_manifest_and_markup_validation(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            p = root / 'demo.yml'
            p.write_text('repo: sd5913/Demo\ntitle: "<Test>"\n')
            card = build.load_card(p, root)
            self.assertEqual(card['action'], 'source')
            self.assertIn('&lt;Test&gt;', build.render_card(card, 1))
            for bad in [
                'repo: sd5913/Demo\ntitle: Test\naction: play\nlink: javascript:alert(1)\n',
                'repo: sd5913/Demo\ntitle: Test\nimage: ../a.png\n',
                'repo: sd5913/Demo\ntitle: Test\nimage: assets/demo.jpg\n',
                'repo: sd5913/Demo\ntitle: Test\ntitle: Twice\n',
                'repo: outsider/Demo\ntitle: Test\n',
                'repo: sd5913/Demo\ntitle: Test\nstudent_id: 1234\n',
            ]:
                p.write_text(bad)
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    build.load_card(p, root)

if __name__ == '__main__':
    unittest.main()
