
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
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images = extract_markdown_images(original_text)
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        for image in images:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    image[0],
                    TextType.IMAGE,
                    image[1],
                )
            )
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes):
    output = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            output.append(old_node)
            continue
        links = extract_markdown_links(old_node.text)
        remaining_text = old_node.text
        for link in links:
            sections = remaining_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                output.append(TextNode(sections[0], TextType.TEXT))
            output.append(
                TextNode(
                    link[0],
                    TextType.LINK,
                    link[1],
                )
            )
            remaining_text = sections[1]
        if remaining_text != "":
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
