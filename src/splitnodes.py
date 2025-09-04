
from textnode import TextType, TextNode
from extract_markdown import extract_markdown_images, extract_markdown_links

def split_nodes_delimiter(old_nodes, delimiter, text_type):

    output = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            output.append(old_node)
            continue
        nodes = old_node.text.split(delimiter)
        position = 0
        for node in nodes:
            if node == "":
                position += 1
                continue
            if position % 2 == 0:
                output.append(TextNode(node, TextType.TEXT))
            else:
                output.append(TextNode(node, text_type))
            position += 1
        if position % 2 == 0:
            raise Exception("Invalid markdown syntax")
    return output


def split_nodes_image(old_nodes):
    output = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            output.append(old_node)
            continue
        images = extract_markdown_images(old_node.text)
        remaining_text = old_node.text
        for i in range(len(images)):
            alt_text, img_link = images[i]
            delimiter = f"![{alt_text}]({img_link})"
            text_nodes = remaining_text.split(delimiter, 1)
            if len(text_nodes) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if text_nodes[0] == "":
                continue
            output.append(TextNode(text_nodes[0], TextType.TEXT))
            output.append(TextNode(alt_text, TextType.IMAGE, img_link))
            remaining_text = text_nodes[1]
        if remaining_text:
            output.append(TextNode(remaining_text, TextType.TEXT))
    return output


def split_nodes_link(old_nodes):
    output = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            output.append(old_node)
            continue
        links = extract_markdown_links(old_node.text)
        remaining_text = old_node.text
        for i in range(len(links)):
            alt_text, link = links[i]
            delimiter = f"[{alt_text}]({link})"
            text_nodes = remaining_text.split(delimiter, 1)
            if len(text_nodes) != 2:
                raise ValueError("invalid markdown, link section not closed")
            if text_nodes[0] == "":
                continue
            output.append(TextNode(text_nodes[0], TextType.TEXT))
            output.append(TextNode(alt_text, TextType.LINK, link))
            remaining_text = text_nodes[1]
        if remaining_text:
            output.append(TextNode(remaining_text, TextType.TEXT))
    return output

def text_to_textnodes(text):
    old_nodes = [TextNode(text, TextType.TEXT)]
    old_nodes = (split_nodes_delimiter(old_nodes, "**", TextType.BOLD))
    old_nodes = (split_nodes_delimiter(old_nodes, "_", TextType.ITALIC))
    old_nodes = (split_nodes_delimiter(old_nodes, "`", TextType.CODE))
    old_nodes = (split_nodes_image(old_nodes))
    old_nodes = (split_nodes_link(old_nodes))
    return old_nodes
