from enum import Enum
import re
from htmlnode import HTMLNode, LeafNode, ParentNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"



class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False

        return (
        self.text == other.text
        and self.text_type == other.text_type
        and self.url == other.url
    )


    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"



def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    
    if text_node.text_type == TextType.TEXT:
            return LeafNode(None, text_node.text)
    if text_node.text_type == TextType.BOLD:
            return LeafNode("b", text_node.text)
    if text_node.text_type == TextType.ITALIC:
            return LeafNode("i", text_node.text)
    if text_node.text_type == TextType.CODE:
            return LeafNode("code",text_node.text)
    if text_node.text_type == TextType.LINK:
            return LeafNode("a", text_node.text, {"href": text_node.url})
    if text_node.text_type == TextType.IMAGE:
            return LeafNode("img", "", {"src":text_node.url, "alt":text_node.text} )
    raise ValueError(f"Invalid text type: {text_node.text_type}")

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        if delimiter not in old_node.text:
            new_nodes.append(old_node)
            continue
        old_splits = old_node.text.split(delimiter)
        if len(old_splits) % 2 == 0:
             raise ValueError("Invalid Markdown syntax")
        for i in range(len(old_splits)):
            if i % 2 == 1:
                new_nodes.append(TextNode(old_splits[i], text_type, None))
            else:
                new_nodes.append(TextNode(old_splits[i], old_node.text_type, None))

    return new_nodes

def extract_markdown_images(text):
     image = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text) 
     return image

def extract_markdown_links(text):
     links = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
     return links

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        images = extract_markdown_images(old_node.text)
        if not images:
            new_nodes.append(old_node)
            continue

        sections = old_node.text

        for image_alt, image_link in images:
            sections = sections.split(f"![{image_alt}]({image_link})", 1)
            if sections[0]:
                new_nodes.append(TextNode(sections[0], old_node.text_type))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            sections = sections[1]
        if sections:
            new_nodes.append(TextNode(sections, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        links = extract_markdown_links(old_node.text)
    
        if not links:
            new_nodes.append(old_node)
            continue
        sections = old_node.text
        
        for links_alt, links_link in links:
            sections = sections.split(f"[{links_alt}]({links_link})", 1)
            
            if sections[0]:
                new_nodes.append(TextNode(sections[0], old_node.text_type))
            new_nodes.append(TextNode(links_alt, TextType.LINK, links_link))
            sections = sections[1]
        if sections:
            new_nodes.append(TextNode(sections, TextType.TEXT))
     
    return new_nodes
def text_to_textnodes(text):
     new_node = [TextNode(text, TextType.TEXT)]
     bold = split_nodes_delimiter(new_node, "**", TextType.BOLD)
     italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
     code = split_nodes_delimiter(italic, "`", TextType.CODE)
     image = split_nodes_image(code)
     link = split_nodes_link(image)
     return link