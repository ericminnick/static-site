from enum import Enum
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
    text_blocks = markdown_to_blocks(markdown)

    for text_block in text_blocks:
        block_type = block_to_block_type(text_block)
        match block_type:
            case BlockType.HEADING:
                prefix = text_block.split(" ")[0]
                header_size = prefix.count("#")
                header = text_block[header_size+1:]
                return text_to_header_node(header, header_size)
            
            case BlockType.CODE:
                code_text = text_block[3:-3]
                return ParentNode("pre", [text_node_to_html_node(TextNode(code_text, TextType.CODE))])
            
            case BlockType.QUOTE:
                quote_lines = text_block.split("\n")
                quote_text = ""
                for line in quote_lines:
                    quote_text += f"{line[1:]}\n"
                quote_nodes = text_to_quote_node(quote_text)
                return quote_nodes
            
            case BlockType.ORDERED_LIST:
                ol_lines = text_block.split("\n")
                ol_text = ""
                for ol_line in ol_lines:
                    ol_text += f"{ol_line[3:]}\n"
                ol_nodes = text_to_ol_node(ol_text)
                return ol_nodes

            case BlockType.UNORDERED_LIST:
                HTMLNode("ul")
            
            case BlockType.PARAGRAPH:
                HTMLNode("p")

def text_to_header_node(text, header_size):
    header_nodes = text_to_textnodes(text)
    final_nodes = []
    for header_node in header_nodes:
        final_nodes.append(text_node_to_html_node(header_node))
    node = ParentNode(f"h{header_size}", final_nodes)
    return node

def text_to_quote_node(text):
    quote_nodes = text_to_textnodes(text)
    final_nodes = []
    for quote_node in quote_nodes:
        final_nodes.append(text_node_to_html_node(quote_node))
    node = ParentNode(f"blockquote", final_nodes)
    return node

def text_to_ol_node(text):
    split_text = text.split("\n")
    ol_nodes = []
    for line in split_text:
        if line == "":
            continue
        ol_nodes.append(text_to_children(line))
    return ParentNode(f"ol", ol_nodes)

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    nodes = []
    for text_node in text_nodes:
        nodes.append(text_node_to_html_node(text_node))
    return ParentNode("li", nodes)

md = """1. **Header**
2. Next line"""
print(markdown_to_html_node(md).to_html())

