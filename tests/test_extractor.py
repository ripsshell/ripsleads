import unittest
from extractor import parse_and_extract

class TestExtractor(unittest.TestCase):
    def test_email_extraction(self):
        html = "<html><body>Contact: test@example.com</body></html>"
        leads, links = parse_and_extract(html, "http://test.com", {})
        self.assertTrue(any(l['email'] == "test@example.com" for l in leads))

if __name__ == "__main__":
    unittest.main()
