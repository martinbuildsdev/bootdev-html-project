from textnode import markdown_to_blocks, block_to_block_type,BlockType, markdown_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode

import os

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            counter = len(block) - len(block.lstrip("#"))
            if counter == 1:
                return block[counter:]
    raise Exception("Header 1 is missing")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
   
    with open(from_path, "r") as file:
        markdown_content = file.read()
    with open(template_path, "r") as file:
        template_content = file.read()
    
    #print(template_content)
    node = markdown_to_html_node(markdown_content)
    html_node = node.to_html()
    title = extract_title(markdown_content)
    template_content = template_content.replace("{{ Title }}", title)
    template_content = template_content.replace("{{ Content }}", html_node)
    template_content = template_content.replace('href="/', f'href="{basepath}')
    template_content = template_content.replace('src="/', f'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as file:
        file.write(template_content)

def generate_pages_recursive(dir_path, template_path, dest_dir_path, basepath):
    entries = os.listdir(dir_path)

    for entry in entries:
        source_path = os.path.join(dir_path, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(source_path):
            if entry.endswith(".md"):
                generate_page(
                    source_path,
                    template_path,
                    os.path.join(dest_dir_path, entry.replace(".md", ".html")),
                    basepath
                )

        else:
            generate_pages_recursive(
                source_path,
                template_path,
                dest_path,
                basepath
            )


