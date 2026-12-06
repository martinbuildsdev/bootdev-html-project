import unittest
from htmlnode import HTMLNode, LeafNode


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
        

        #print(node)
        #print(node2)
        #print(node3)
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        node1 = LeafNode("p", "Hello, world!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        self.assertEqual(node1.to_html(), '<p href="https://www.google.com">Hello, world!</p>')
        print(node1.to_html())

if __name__ == "__main__":
    unittest.main()