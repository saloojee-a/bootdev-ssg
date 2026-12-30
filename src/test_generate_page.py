import unittest

from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_eq(self):
        h1 = "# Hello"
        result = extract_title(h1)
        self.assertEqual("Hello", result)

    def test_eq2(self):
        h1 = "# Hello World"
        result = extract_title(h1)
        self.assertEqual("Hello World", result)

    def test_err(self):
        h1 = "Hello"
        with self.assertRaises(ValueError):
            extract_title(h1)
