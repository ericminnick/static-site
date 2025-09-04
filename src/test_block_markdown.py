import unittest

from block_markdown import block_to_block_type, markdown_to_blocks, BlockType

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

if __name__ == "__main__":
    unittest.main()

