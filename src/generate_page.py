from extract_markdown import markdown_to_html_node

def generate_page(from_path, template_path, dest_page):
    print(f"Generating page from {from_path} to {dest_page} using {template_path}")

    try:
        with open(f"{from_path}", "r") as file:
            content = file.read()
    except FileNotFoundError:
            print(f"Error: The file {from_path} was not found")

    try:
        with open(f"{template_path}", "r") as file:
            template = file.read()
    except FileNotFoundError:
            print(f"Error: The file {template_path} was not found")

html_content = markdown_to_html_node(content).to_html()
print(html_content)
