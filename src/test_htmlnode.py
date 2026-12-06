import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_tag(self):
        node = HTMLNode(
    tag="p",
    value="Tere maailm!",
    children=None,
    props={"class": "paragraph", "id": "intro"}
)

        node2 = HTMLNode(
    tag="a",
    value="Google",
    children=None,
    props={"href": "https://www.google.com", "target": "_blank"}
)

        node3 = HTMLNode(
    tag="div",
    value=None,
    children=[
        HTMLNode(tag="h1", value="Pealkiri"),
        HTMLNode(tag="p", value="See on tekst.")
    ],
    props={"class": "container"}
)
        

        print(node)
        print(node2)
        print(node3)
if __name__ == "__main__":
    unittest.main()