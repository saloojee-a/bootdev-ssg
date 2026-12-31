import os

from markdown_to_html_node import markdown_to_html_node


def extract_title(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()

    raise ValueError("No H1 found.")


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    content_file = open(from_path, "r")
    article_content = content_file.read()

    template_file = open(template_path, "r")
    template_content = template_file.read()

    md_to_string = markdown_to_html_node(article_content).to_html()
    article_title = extract_title(article_content)

    article = template_content.replace("{{ Title }}", article_title)
    article = article.replace("{{ Content }}", md_to_string)
    article = article.replace('href="/', f'href="{basepath}')
    article = article.replace('src="/', f'src="{basepath}')

    write_path = os.path.dirname(dest_path)
    os.makedirs(write_path, exist_ok=True)

    dest_file = open(dest_path, "w")
    dest_file.write(article)
