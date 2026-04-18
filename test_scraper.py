import unittest
from unittest.mock import patch, MagicMock
from scraper import parse_items

class TestScraper(unittest.TestCase):
    def test_parse_items_available(self):
        sample_html = """
        <div class="grid__item">
            <a class="full-unstyled-link">Chiikawa Plush</a>
            <span class="price-item--regular">$10.00</span>
        </div>
        """
        items = parse_items(sample_html)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['name'], 'Chiikawa Plush')
        self.assertEqual(items[0]['price'], '$10.00')
        self.assertFalse(items[0]['sold_out'])

    def test_parse_items_sold_out(self):
        sample_html = """
        <div class="grid__item">
            <a class="full-unstyled-link">Hachiware Mascot</a>
            <span class="price-item--regular">$8.00</span>
            <span class="badge--sold-out">売り切れ</span>
        </div>
        """
        items = parse_items(sample_html)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['name'], 'Hachiware Mascot')
        self.assertTrue(items[0]['sold_out'])

    def test_parse_items_multiple(self):
        sample_html = """
        <div class="grid__item">
            <a class="full-unstyled-link">Item 1</a>
            <span class="price-item--regular">$5.00</span>
        </div>
        <div class="grid__item">
            <a class="full-unstyled-link">Item 2</a>
            <span class="price-item--regular">$15.00</span>
            <span class="sold-out-v2">売り切れ</span>
        </div>
        """
        items = parse_items(sample_html)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]['name'], 'Item 1')
        self.assertFalse(items[0]['sold_out'])
        self.assertEqual(items[1]['name'], 'Item 2')
        self.assertTrue(items[1]['sold_out'])

    def test_parse_items_empty(self):
        items = parse_items("")
        self.assertEqual(len(items), 0)

    def test_parse_items_no_products(self):
        sample_html = "<html><body><div>No products here</div></body></html>"
        items = parse_items(sample_html)
        self.assertEqual(len(items), 0)

if __name__ == '__main__':
    unittest.main()
