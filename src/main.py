from textnode import TextNode, TextType
from markdown_to_html import generate_page, generate_pages_recursive
import os
import shutil
import sys

basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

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
    
    
          
    copy_files("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)
    #generate_page("content/index.md", "template.html", "public/index.html")
    #generate_page("content/blog/glorfindel/index.md", "template.html", "public/blog/glorfindel/index.html")
    #generate_page("content/blog/tom/index.md", "template.html", "public/blog/tom/index.html")
    #generate_page("content/blog/majesty/index.md", "template.html", "public/blog/majesty/index.html")
    #generate_page("content/contact/index.md", "template.html", "public/contact/index.html")     
main()
