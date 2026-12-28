import re

from block_type import BlockType, block_to_block_type
from htmlnode import HTMLNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


def markdown_to_html_node(markdown) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)

        # quote
        if block_type == BlockType.QUOTE:
            result = quote_to_html_node(block)
            block_nodes.append(result)

        # unordered list
        if block_type == BlockType.UNORDERED_LIST:
            result = ul_to_html_node(block)
            block_nodes.append(result)

        # ordered list
        if block_type == BlockType.ORDERED_LIST:
            result = ol_to_html_node(block)
            block_nodes.append(result)

        # code
        if block_type == BlockType.CODE:
            result = code_to_html_node(block)
            block_nodes.append(result)

        # heading
        if block_type == BlockType.HEADING:
            result = heading_to_html_node(block)
            block_nodes.append(result)

        # paragraph
        if block_type == BlockType.PARAGRAPH:
            result = paragraph_to_html_node(block)
            block_nodes.append(result)

    parent = ParentNode("div", block_nodes)
    return parent


def text_to_children(text) -> list[HTMLNode]:
    children = []

    text_nodes = text_to_textnodes(text)
    for text_node in text_nodes:
        leaf_node = text_node_to_html_node(text_node)
        children.append(leaf_node)

    return children


def quote_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        line = line.removeprefix(">")
        line = line.strip()
        new_lines.append(line)
    text = " ".join(new_lines)

    html_nodes = text_to_children(text)

    result = ParentNode("blockquote", html_nodes)
    return result


def ul_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    html_nodes: list[HTMLNode] = []
    for line in lines:
        line = line.removeprefix("- ")
        line = line.strip()
        children = text_to_children(line)
        html_nodes.append(ParentNode("li", children))

    result = ParentNode("ul", html_nodes)
    return result


def ol_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    html_nodes: list[HTMLNode] = []
    for line in lines:
        line = re.sub(r"^\d+\. ", "", line)
        line = line.strip()
        children = text_to_children(line)
        html_nodes.append(ParentNode("li", children))

    result = ParentNode("ol", html_nodes)
    return result


def code_to_html_node(block: str) -> HTMLNode:
    code_text = block.removeprefix("```")
    code_text = code_text.replace("\n", "", 1)
    code_text = code_text.removesuffix("```")
    text_node = TextNode(code_text, TextType.CODE)
    code_node = text_node_to_html_node(text_node)
    result = ParentNode("pre", [code_node])
    return result


def heading_to_html_node(block: str) -> HTMLNode:
    split_header = block.split(" ", 1)
    header_size = len(split_header[0])
    children = text_to_children(split_header[1])
    result = ParentNode(f"h{header_size}", children)
    return result


def paragraph_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        line = line.strip()
        new_lines.append(line)

    text = " ".join(new_lines)

    html_nodes = text_to_children(text)

    result = ParentNode("p", html_nodes)
    return result
