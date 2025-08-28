

from textnode import TextType, TextNode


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

