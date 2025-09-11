import unittest

from extract_markdown import extract_markdown_links, extract_markdown_images, extract_title

class TestMarkdownExtract(unittest.TestCase):

    def test_link(self):
        link = "[Click Here](https://www.google.com)"
        self.assertEqual(extract_markdown_links(link), [('Click Here', 'https://www.google.com')])

    def test_image(self):
        image = "![Alt Text](https://www.google.com)"
        self.assertEqual(extract_markdown_images(image), [('Alt Text', 'https://www.google.com')])

    def test_link_wrong(self):
        image = "![Alt Text](https://www.google.com)"
        self.assertEqual(extract_markdown_links(image), [])

    def test_image_wrong(self):
        link = "[Click Here](https://www.google.com)"
        self.assertEqual(extract_markdown_images(link), [])

    def test_extract_title_h1(self):
        title = "# Title"
        self.assertEqual(extract_title(title), "Title")

    def test_extract_title_h2(self):
        title = "## Title"
        with self.assertRaises(Exception):
            extract_title(title)

    def test_extract_title_noheader(self):
        title = "Title"
        with self.assertRaises(Exception):
            extract_title(title)
        

if __name__ == "__main__":
    unittest.main()
