from extract_markdown_images import extract_markdown_images
from extract_markdown_links import extract_markdown_links
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_old_node = old_node.text.split(delimiter)
        if len(split_old_node) % 2 == 0:
            raise Exception("error: invalid markdown syntax")

        for i, text in enumerate(split_old_node):
            if text == "":
                continue
            if i % 2 != 0:
                new_formatted_node = TextNode(text, text_type)
                new_nodes.append(new_formatted_node)
                continue
            new_text_node = TextNode(text, TextType.TEXT)
            new_nodes.append(new_text_node)

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        original_text = node.text
        matches = extract_markdown_images(original_text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        for match in matches:
            image_alt = match[0]
            image_link = match[1]
            sections = original_text.split(f"![{image_alt}]({image_link})", 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        original_text = node.text
        matches = extract_markdown_links(original_text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        for match in matches:
            link_text = match[0]
            link_url = match[1]
            sections = original_text.split(f"[{link_text}]({link_url})", 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes
