import unittest
from textnode import TextNode, TextType, text_node_to_html_node, split_nodes_delimiter,extract_markdown_images, extract_markdown_links, split_nodes_image, text_to_textnodes, markdown_to_blocks, block_to_block_type,markdown_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        node3 = TextNode("This is node a same", TextType.ITALIC)
        self.assertEqual(node, node2)
        self.assertNotEqual(node, node3)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node1 = TextNode("This is a link node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        html_node1 = text_node_to_html_node(node1)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
        #print(html_node1)
        node = TextNode("This is `text` with a `code` block word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        #print(f"Split:{new_nodes}")

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        matches2 = extract_markdown_links("This is text with an [image](https://i.imgur.com/zjjcJKZ.png)")
        
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches2)
    def test_split_images(self):
        node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
        new_nodes,
        )

    def test_text_to_textnodes(self):
        node = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(node)
        #print(f"End result:{nodes}")

    def test_markdown_to_blocks(self):
        md = """
        This is **bolded** paragraph

        This is another paragraph with _italic_ text and `code` here
        This is the same paragraph on a new line

        - This is a list
        - with items
        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
            )
        

    def test_paragraphs(self):
            md = """
            ```
            This is text that _should_ remain
            the **same** even with inline stuff
            ```
            """

            node = markdown_to_html_node(md)

            html = node.to_html()
            print(html)
            #self.assertEqual(
              #  html,
            #    "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
           # )


    #def test_codeblock(self):
     #   md = """
    #```
    #This is text that _should_ remain
    #the **same** even with inline stuff
    #```
    #"""

    #node = markdown_to_html_node(md)
    #html = node.to_html()
    #self.assertEqual(
     #   html,
     #   "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    #)


if __name__ == "__main__":
    unittest.main()