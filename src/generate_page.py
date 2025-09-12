import os
from os.path import isfile
from block_markdown import markdown_to_html_node
from extract_markdown import extract_title


def generate_pages_recursive(basepath, from_path_dir, template_path, dest_path_dir):
    print(f"Generating pages from {from_path_dir} to {dest_path_dir} using {template_path}")
    os.makedirs(dest_path_dir, exist_ok=True)

    from_files = os.listdir(from_path_dir)
    for item in from_files:
        if isfile(f"{from_path_dir}/{item}"):
            try:
                with open(f"{from_path_dir}/{item}", "r") as file:
                    content = file.read()
                    file.close()
                    try:
                        with open(f"{template_path}", "r") as file:
                            template = file.read()
                            file.close()
                            title = extract_title(content)
                            html_content = markdown_to_html_node(content).to_html()
                            output = template.replace('{{ Title }}', title)
                            output = output.replace("{{ Content }}", html_content)
                            output = output.replace('href="/', f'href="{basepath}')
                            output = output.replace('src="/', f'src="{basepath}')
                            try:
                                file_name = item.split(".")[0]
                                with open(f"{dest_path_dir}/{file_name}.html", "w") as file:
                                    file.write(output)
                            except FileNotFoundError:
                                print(f"Error: The file {dest_path_dir}/{item} was not found 3")
                    except FileNotFoundError:
                            print(f"Error: The file {template_path} was not found 2")
            except FileNotFoundError:
                    print(f"Error: The file {from_path_dir}/{item} was not found 1")
        else:
            generate_pages_recursive(basepath, os.path.join(from_path_dir, item), template_path, f"{dest_path_dir}/{item}")

