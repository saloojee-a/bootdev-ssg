import os
import shutil

from generate_page import generate_page
from textnode import TextNode, TextType


def main():
    if os.path.exists("./public"):
        shutil.rmtree("./public")

    path = os.path.join(os.getcwd(), "static")
    public = os.path.join(os.getcwd(), "public")
    copy_static(path, public)

    content = os.path.join(os.getcwd(), "content")
    generate_pages_recursive(content, public)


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


def generate_pages_recursive(content: str, public: str) -> None:
    template = os.path.join(os.getcwd(), "template.html")
    for name in os.listdir(content):
        full = os.path.join(content, name)
        if os.path.isfile(full):
            stripped_name = name.split(".")
            dest = os.path.join(public, f"{stripped_name[0]}.html")
            generate_page(full, template, dest)
        elif os.path.isdir(full):
            generate_pages_recursive(full, os.path.join(public, name))


main()
