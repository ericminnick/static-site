import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html(self):
        prop = {

                "href": "https://www.google.com",
                "target": "_blank",
                }
        node = HTMLNode("p", "Text", None, prop)
        self.assertEqual(node.props_to_html(), f' href="https://www.google.com" target="_blank"')

    def test_repr_htmlnode(self):
        node = HTMLNode("p", "Text",)
        self.assertEqual(repr(node), f"HTMLNode(p, Text, None, None)")

    def test_to_html(self):
        node = HTMLNode("p", "Text",)
        with self.assertRaises(NotImplementedError):
            node.to_html()


class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_link(self):
        prop = {"href": "https://www.google.com",}
        node = LeafNode("a", "Click Me", prop)
        self.assertEqual(node.to_html(), f'<a href="https://www.google.com">Click Me</a>')

    def test_value_error(self):
        node = LeafNode("a", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_no_tag(self):
        node = LeafNode(None, "Filler")
        self.assertEqual(node.to_html(), "Filler")

class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    

if __name__ == "__main__":
    unittest.main()
