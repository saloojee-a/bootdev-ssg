from src.textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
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
