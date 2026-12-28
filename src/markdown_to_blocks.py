def markdown_to_blocks(markdown) -> list[str]:
    result = []
    blocks = markdown.split("\n\n")
    for block in blocks:
        new_block = block.strip("\n")
        if new_block.strip() != "":
            result.append(new_block)

    return result
