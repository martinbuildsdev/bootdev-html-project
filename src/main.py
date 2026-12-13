from textnode import TextNode, TextType
from markdown_to_html import generate_page
import os
import shutil

def copy_files(source, destination):
        if os.path.exists(destination):
            shutil.rmtree(destination)

        os.mkdir(destination)
        files = os.listdir(source)
        for file in files:
            source_path = os.path.join(source, file)
            if os.path.isfile(source_path):
                shutil.copy(source_path, destination)
                print(f"Copied {source_path} to {destination}")
            else:
                new_dest = os.path.join(destination, file)
                copy_files(source_path, new_dest)


def main():
    node = TextNode("Hello world", TextType.TEXT)
    print(node)
    
          
    copy_files("static", "public")
    generate_page("content/index.md", "template.html", "public/index.html")  
main()
