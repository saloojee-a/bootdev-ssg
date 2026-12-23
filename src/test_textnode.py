import unittest

from textnode import TextNode, TextType, text_node_to_html_node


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

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        italic_node = text_node_to_html_node(node)
        self.assertEqual(italic_node.tag, "i")
        self.assertEqual(italic_node.value, "This is an italic text node")

    def test_link_text(self):
        node = TextNode("This is a link node", TextType.LINK, "https://www.boot.dev")
        link_node = text_node_to_html_node(node)
        self.assertEqual(link_node.tag, "a")
        self.assertEqual(link_node.props["href"], "https://www.boot.dev")


if __name__ == "__main__":
    unittest.main()
