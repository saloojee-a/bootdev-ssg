from http.client import UnimplementedFileMode


class HTMLNode:
    def __init__(
        self,
        tag: str = None,
        value: str = None,
        children: [HTMLNode] = None,
        props: dict[str, str] = None,
    ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> None:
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
