import re

def extract_markdown_links(text):
    link = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return link

def extract_markdown_images(text):
    link = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return link

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if "#" in line:
            hashes = line.split(" ")[0]
            if len(hashes) > 1:
                continue
            elif len(hashes) == 1:
                return line[2:].strip()
    raise Exception("no h1 header found")

print(extract_title("# Hello"))
