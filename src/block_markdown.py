from enum import Enum
from typing import final
from htmlnode import HTMLNode, ParentNode, LeafNode
from splitnodes import text_to_textnodes
from textnode import TextType, TextNode, text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"



def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    output = []
    for block in blocks:
        raw = block.strip()
        if raw == "":
            continue
        output.append(raw)
    return output

def block_to_block_type(text):
    first_chars = text[:7]
    if "# " in first_chars:
        prefix = text.split(" ")[0]
        if len(prefix) > 6:
            raise ValueError("heading prefix too long")
        return BlockType.HEADING
    elif "```" in first_chars:
        if text[-3:] != "```":
            raise ValueError("code block not properly closed")
        return BlockType.CODE
    elif ">" in first_chars:
        lines = text.split("\n")
        for line in lines:
            if line[0] != ">":
                raise ValueError("quote block missing proper prefix")
        return BlockType.QUOTE
    elif "- " in first_chars:
        lines = text.split("\n")
        for line in lines:
            if line[:2] != "- ":
                raise ValueError("unordered list entry not prefixed correctly")
        return BlockType.UNORDERED_LIST
    elif ". " in first_chars:
        i = 1
        lines = text.split("\n")
        for line in lines:
            try:
                if int(line[0]) != i:
                    raise ValueError("ordered list is not ordered properly")
                if line[1:3] != ". ":
                    raise ValueError("not a proper ordered list format")
            except ValueError:
                raise ValueError("character for ordered list is not a number")
            i += 1
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)
    return ParentNode("div", children, None)


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.PARAGRAPH:
            return paragraph_to_html_node(block)
        case BlockType.HEADING:
            return heading_to_html_node(block)
        case BlockType.CODE:
            return code_to_html_node(block)
        case BlockType.ORDERED_LIST:
            return olist_to_html_node(block)
        case BlockType.UNORDERED_LIST:
            return ulist_to_html_node(block)
        case BlockType.QUOTE:
            return quote_to_html_node(block)
    raise ValueError("invalid block type")

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children


def paragraph_to_html_node(block):
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)


def heading_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    if level + 1 >= len(block):
        raise ValueError(f"invalid heading level: {level}")
    text = block[level + 1 :]
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)


def code_to_html_node(block):
    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("invalid code block")
    text = block[3:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])


def olist_to_html_node(block):
    items = block.split("\n")
    html_items = []
    for item in items:
        text = item[3:]
        children = text_to_children(text)
        html_items.append(ParentNode("li", children))
    return ParentNode("ol", html_items)


def ulist_to_html_node(block):
    items = block.split("\n")
    html_items = []
    for item in items:
        text = item[2:]
        children = text_to_children(text)
        html_items.append(ParentNode("li", children))
    return ParentNode("ul", html_items)


def quote_to_html_node(block):
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        new_lines.append(line.lstrip(">").strip())
    content = " ".join(new_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)

