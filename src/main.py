import os
import shutil

from generate_page import generate_page
from textnode import TextNode, TextType


def main():

    node = TextNode("this is some anchor text", TextType.LINK, "https://www.boot.dev")

    print(node)

    if os.path.exists("./public"):
        shutil.rmtree("./public")

    path = os.path.join(os.getcwd(), "static")
    public = os.path.join(os.getcwd(), "public")
    copy_static(path, public)

    generate_page("content/index.md", "template.html", "public/index.html")


def copy_static(path: str, public: str) -> None:
    if not os.path.isdir(public):
        os.mkdir(public)

    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isfile(full):
            shutil.copy(full, public)
            print(f"{full} -> {os.path.join(public, name)}")
        elif os.path.isdir(full):
            copy_static(full, os.path.join(public, name))


main()
