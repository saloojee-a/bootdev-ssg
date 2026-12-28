import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(text: str) -> BlockType:
    # headings
    if re.fullmatch(r"#{1,6} .+", text):
        return BlockType.HEADING

    # multiline code block
    if re.fullmatch(r"```[^\n]*\n[\s\S]*?^```", text, re.MULTILINE):
        return BlockType.CODE

    lines = text.splitlines()

    # quote block
    if lines and all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # unordered list
    if lines and all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # ordered list
    if lines and all(re.match(r"\d+\. ", line) for line in lines):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
