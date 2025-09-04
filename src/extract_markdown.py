import re

def extract_markdown_links(text):
    link = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return link

def extract_markdown_images(text):
    link = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return link

