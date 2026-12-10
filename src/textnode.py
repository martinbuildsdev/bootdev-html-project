from enum import Enum
import re
from htmlnode import HTMLNode, LeafNode, ParentNode

class BlockType(Enum):
     PARAGRAPH = "paragraph"
     HEADING = "heading"
     CODE = "code"
     QUOTE = "quote"
     UNORDERED_LIST = "unordered_list"
     ORDERED_LIST = "ordered_list"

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

def markdown_to_blocks(markdown):
    new_blocks = []
    result = ""
    blocks = re.split(r"\n[ \t]*\n", markdown)
    for block in blocks:
        block = block.strip()
        if block:
            if "\n" in block:
                news = block.split("\n")
                lines = [new.strip() for new in news]
                result = "\n".join(lines)
                new_blocks.append(result)
            else:
                new_blocks.append(block)

    return new_blocks

def block_to_block_type(blocks):
        lines = blocks.split("\n")
        
        if re.match(r"^#{1,6} .+", blocks):
            return BlockType.HEADING
        if blocks.startswith("```\n") and blocks.endswith("```"):
            return BlockType.CODE
        
        if all(line.startswith(">") for line in lines):
             return BlockType.QUOTE
        if all(line.startswith("- ") for line in lines):
             return BlockType.UNORDERED_LIST
        ordered = True
        for i, line in enumerate(lines, start=1):
            match = re.match(r"^(\d+)\. ", line)
            if not match or int(match.group(1)) != i:
                ordered = False
                break

        if ordered:
            return BlockType.ORDERED_LIST
        
        
        
        return BlockType.PARAGRAPH
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    
    html_nodes = []
    for block in blocks:
        print(block)
        block_type = block_to_block_type(block)
        #print(type)
        if block_type == BlockType.PARAGRAPH:
            nodes = text_to_textnodes(block)
            children = []
            for node in nodes:
                children.append(text_node_to_html_node(node))

            html_nodes.append(ParentNode("p", children))

        if block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            list_items = []
            for line in lines:
                line = line[3:]
                nodes = text_to_textnodes(line)
                for node in nodes:
                    first = text_node_to_html_node(node)
                    list_items.append(ParentNode("li", [first]))
            html_nodes.append(ParentNode("ol", list_items))

        if block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            list_items = []
            for line in lines:
                line = line[2:]
                nodes = text_to_textnodes(line)
                for node in nodes:
                    first = text_node_to_html_node(node)
                    list_items.append(ParentNode("li", [first]))
            html_nodes.append(ParentNode("ul", list_items))

        if block_type == BlockType.QUOTE:
            lines = block.split("\n")
            
            list_items = []
            for line in lines:
                line = line[1:].lstrip()
                nodes = text_to_textnodes(line)
                for node in nodes:
                    list_items.append(text_node_to_html_node(node))
            html_nodes.append(ParentNode("blockquote", list_items))
        if block_type == BlockType.HEADING:
            counter = len(block) - len(block.lstrip("#"))
            
            lines = block.split("\n")
            list_items = []
            for line in lines:
                line = line[counter:].lstrip()
                nodes = text_to_textnodes(line)
                for node in nodes:
                        list_items.append(text_node_to_html_node(node))
            html_nodes.append(ParentNode(f"h{counter}", list_items))
        if block_type == BlockType.CODE:
            code_text = block[4:-3]
            
            text_node = TextNode(code_text, TextType.TEXT)
            list_items = []
            
            
            list_items.append(ParentNode("code",[text_node_to_html_node(text_node)]))
            html_nodes.append(ParentNode("pre", list_items))
             
             
              
    return ParentNode("div", html_nodes)
               





            
     
       
        