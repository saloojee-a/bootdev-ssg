import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq2(self):
        node3 = TextNode("This is a link", TextType.LINK, "https://www.boot.dev")

        node4 = TextNode("This is a link", TextType.LINK, "https://www.boot.dev")

        self.assertEqual(node3, node4)

    def test_neq(self):
        node5 = TextNode("This is a link", TextType.LINK, "https://www.boot.dev")

        node6 = TextNode("This is a link", TextType.LINK)

        self.assertNotEqual(node5, node6)

    def test_neq2(self):
        node7 = TextNode("This is a link", TextType.LINK, "https://www.boot.dev")

        node8 = TextNode("This is another link", TextType.LINK, "https://www.boot.dev")

        self.assertNotEqual(node7, node8)


if __name__ == "__main__":
    unittest.main()
