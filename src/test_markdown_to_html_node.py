import unittest

from markdown_to_html_node import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings_all_levels(self):
        for level in range(1, 7):
            with self.subTest(level=level):
                md = f"{'#' * level} Heading {level}"
                node = markdown_to_html_node(md)
                html = node.to_html()
                self.assertEqual(
                    html,
                    f"<div><h{level}>Heading {level}</h{level}></div>",
                )

    def test_heading_with_inline_formatting(self):
        md = "## This is **bold** and _italic_ and `code`"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>This is <b>bold</b> and <i>italic</i> and <code>code</code></h2></div>",
        )

    def test_quote(self):
        md = """
> This is a quote
> with multiple lines
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with multiple lines</blockquote></div>",
        )

    def test_quote_with_inline_formatting(self):
        md = """
> A quote with **bold** and _italic_
> and a `code` span
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>A quote with <b>bold</b> and <i>italic</i> and a <code>code</code> span</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- First item
- Second item
- Third item
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First item</li><li>Second item</li><li>Third item</li></ul></div>",
        )

    def test_unordered_list_with_inline_formatting(self):
        md = """
- First **bold** item
- Second _italic_ item
- Third `code` item
- Fourth [link](https://boot.dev) item
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><ul><li>First <b>bold</b> item</li><li>Second <i>italic</i> item</li><li>Third <code>code</code> item</li><li>Fourth <a href="https://boot.dev">link</a> item</li></ul></div>',
        )

    def test_ordered_list(self):
        md = """
1. First item
2. Second item
3. Third item
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First item</li><li>Second item</li><li>Third item</li></ol></div>",
        )

    def test_ordered_list_with_inline_formatting(self):
        md = """
1. First **bold** item
2. Second _italic_ item
3. Third `code` item
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First <b>bold</b> item</li><li>Second <i>italic</i> item</li><li>Third <code>code</code> item</li></ol></div>",
        )

    def test_mixed_blocks(self):
        md = """
# My Title

This is a paragraph with **bold** text.

> This is a quote

- Unordered item one
- Unordered item two

1. Ordered item one
2. Ordered item two

```
code **block**
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div>"
            "<h1>My Title</h1>"
            "<p>This is a paragraph with <b>bold</b> text.</p>"
            "<blockquote>This is a quote</blockquote>"
            "<ul><li>Unordered item one</li><li>Unordered item two</li></ul>"
            "<ol><li>Ordered item one</li><li>Ordered item two</li></ol>"
            "<pre><code>code **block**\n</code></pre>"
            "</div>",
        )

    def test_paragraph_with_links_and_images(self):
        md = "This has a [link](https://boot.dev) and an ![image](https://example.com/img.png)."

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><p>This has a <a href="https://boot.dev">link</a> and an <img src="https://example.com/img.png" alt="image"></img>.</p></div>',
        )

    def test_empty_markdown(self):
        node = markdown_to_html_node("")

        html = node.to_html()
        self.assertEqual(html, "<div></div>")
