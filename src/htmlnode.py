class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: list["HTMLNode"] | None = None,
        props: dict[str, str] | None = None,
    ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props is None or len(self.props) == 0:
            return ""

        result = ""
        for key, value in self.props.items():
            result += f'{key}="{value}" '

        return result.strip()

    def __repr__(self):
        print(
            f"HTMLNode: {self}\nTag: {self.tag}\nValue: {self.value}\nChildren: {self.children}\nProps: {self.props}"
        )


class LeafNode(HTMLNode):
    def __init__(
        self,
        tag: str | None,
        value: str,
        props: dict[str, str] | None = None,
    ):
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("all leaf nodes must have a value")

        if self.tag is None:
            return self.value

        props = self.props_to_html()
        return f"<{self.tag}{' ' + props if props else ''}>{self.value}</{self.tag}>"

    def __repr__(self):
        print(
            f"HTMLNode: {self}\nTag: {self.tag}\nValue: {self.value}\nProps: {self.props}"
        )


class ParentNode(HTMLNode):
    def __init__(
        self, tag: str, children: list["HTMLNode"], props: dict[str, str] | None = None
    ):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("tag for parent node must not be None")

        if self.children is None:
            raise ValueError("parent node must have children")

        contents = ""
        for child in self.children:
            contents += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{contents}</{self.tag}>"
