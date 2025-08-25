import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_neq_type(self):
        node3 = TextNode("This is a text node", TextType.BOLD)
        node4 = TextNode("This is a text node", TextType.LINK)
        self.assertNotEqual(node3, node4)

    def test_neq_text(self):
        node5 = TextNode("This is a text node", TextType.BOLD)
        node6 = TextNode("This is a bold text node", TextType.BOLD)
        self.assertNotEqual(node5, node6)

    def test_value(self):
        node7 = TextNode("This is a text node", TextType.BOLD, "http://boot.dev")
        self.assertEqual("TextNode(This is a text node, bold, http://boot.dev)", repr(node7))

if __name__ == "__main__":
    unittest.main()
