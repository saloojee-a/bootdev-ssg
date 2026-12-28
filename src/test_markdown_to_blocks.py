import unittest

from markdown_to_blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_single_markdown_line(self):
        md = "# This is just a title"
        result = markdown_to_blocks(md)
        self.assertEqual(result, ["# This is just a title"])

    def test_strip_whitepsace(self):
        md = "\n\nI'm really far down the page"
        result = markdown_to_blocks(md)
        self.assertEqual(result, ["I'm really far down the page"])
