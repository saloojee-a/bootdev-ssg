import unittest

from block_type import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_paragraph(self):
        text = "This is a normal paragraph."
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_heading(self):
        for level in range(1, 7):
            text = f"{'#' * level} Heading {level}"
            with self.subTest(level=level):
                self.assertEqual(block_to_block_type(text), BlockType.HEADING)

    def test_code(self):
        text = "```\nThis is a code block.\n```"
        self.assertEqual(block_to_block_type(text), BlockType.CODE)

    def test_quote(self):
        text = "> First line\n> Second line"
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)

    def test_unordered_list(self):
        text = "- First item\n- Second item"
        self.assertEqual(block_to_block_type(text), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        text = "1. First item\n2. Second item"
        self.assertEqual(block_to_block_type(text), BlockType.ORDERED_LIST)
