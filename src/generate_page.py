from block_markdown import markdown_to_html_node
from extract_markdown import extract_title

def generate_page(from_path, template_path, dest_page):
    print(f"Generating page from {from_path} to {dest_page} using {template_path}")

    try:
        with open(f"{from_path}", "r") as file:
            content = file.read()
            file.close()
            try:
                with open(f"{template_path}", "r") as file:
                    template = file.read()
                    file.close()
                    title = extract_title(content)
                    content = content.split(title)[1]
                    html_content = markdown_to_html_node(content).to_html()
                    output = template.replace('{{ Title }}', title)
                    output = output.replace("{{ Content }}", html_content)
                    print(content)
                    try:
                        with open(f"{dest_page}", "w") as file:
                            file.write(output)
                    except FileNotFoundError:
                        print(f"Error: The file {dest_page} was not found")
            except FileNotFoundError:
                    print(f"Error: The file {template_path} was not found")
    except FileNotFoundError:
            print(f"Error: The file {from_path} was not found")
