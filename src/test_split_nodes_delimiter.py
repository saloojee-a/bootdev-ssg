import unittest

from split_nodes_delimiter import split_nodes_delimiter
from src.textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_eq(self):
        node = TextNode("this should be **bold**", TextType.TEXT)
        nodes = [node]
        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(result[1], TextNode("bold", TextType.BOLD))

    def test_split_bold_delimiter(self):
        nodes = [TextNode("this should be **bold**", TextType.TEXT)]

        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("this should be ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
            ],
        )
