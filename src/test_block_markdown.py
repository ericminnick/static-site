import unittest

from block_markdown import block_to_block_type, markdown_to_blocks, BlockType, markdown_to_html_node

class TestBlockMarkdownExtract(unittest.TestCase):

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

    def test_block_to_block_heading(self):
        md = "# HEADING"
        md2 = "###### HEADING6"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
        self.assertEqual(block_to_block_type(md2), BlockType.HEADING) 


    def test_block_to_block_code(self):
        md = "```Code Block```"
        self.assertEqual(block_to_block_type(md), BlockType.CODE)
    
    def test_block_to_block_quote(self):
        md = ">Quote"
        self.assertEqual(block_to_block_type(md), BlockType.QUOTE)

    def test_block_to_block_unordered_list(self):
        md = """- One
- Two
- Three"""
        self.assertEqual(block_to_block_type(md), BlockType.UNORDERED_LIST)

    def test_block_to_block_ordered_list(self):
        md = """1. One
2. Two
3. Three"""
        self.assertEqual(block_to_block_type(md), BlockType.ORDERED_LIST)

    def test_block_to_block_paragraph(self):
        md = "Paragraph"
        self.assertEqual(block_to_block_type(md), BlockType.PARAGRAPH)


    def test_markdown_to_html_node_code(self):
        md = """```Code block with {some_code}```"""
        self.assertEqual(markdown_to_html_node(md).to_html(),
            "<div><pre><code>Code block with {some_code}</code></pre></div>")

    def test_markdown_to_html_node_quote(self):
        md = """>Quote is **here**
>More quotes"""
        self.assertEqual(markdown_to_html_node(md).to_html(),
                         "<div><blockquote>Quote is <b>here</b>\nMore quotes</blockquote></div>")

    def test_markdown_to_html_paragraph(self):
        md = """Text is _italic_
But **bold** here"""
        self.assertEqual(markdown_to_html_node(md).to_html(),
                         "<div><p>Text is <i>italic</i>\nBut <b>bold</b> here</p></div>")

    def test_markdown_to_html_ulist(self):
        md = """- First item _italic_
- Second item **bold**"""
        self.assertEqual(markdown_to_html_node(md).to_html(),
                         "<div><ul><li>First item <i>italic</i></li><li>Second item <b>bold</b></li></ul></div>")
    
    def test_markdown_to_html_olist(self):
        md = """1. First item _italic_
2. Second item **bold**"""
        self.assertEqual(markdown_to_html_node(md).to_html(),
                         "<div><ol><li>First item <i>italic</i></li><li>Second item <b>bold</b></li></ol></div>")


if __name__ == "__main__":
    unittest.main()

