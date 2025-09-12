import os
import shutil
import pathlib
import sys

from generate_page import generate_pages_recursive

def copy_folder_contents(directory, public):
    if os.path.exists(directory):
        pass
    else:
        raise Exception("directory not found")
    if not os.path.exists(public):
        os.mkdir(public)
    abs_path = pathlib.Path(directory)
    directory_contents = os.listdir(abs_path)
    for item in directory_contents:
        if os.path.isfile(f"{abs_path}/{item}"):
            print(f"{item} copied")
            shutil.copy(f"{abs_path}/{item}", f"{public}/{item}")
        else:
            print(f"{item} folder created")
            os.mkdir(f"{public}/{item}")
            copy_folder_contents(f"{directory}/{item}", f"{public}/{item}")

def main():
    
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = '/'

    static = os.path.abspath("static")
    content = os.path.abspath("content")

    public = os.path.abspath("docs")

    if os.path.exists(public):
        shutil.rmtree(public)

    copy_folder_contents(static, public)
    generate_pages_recursive(basepath, content, "template.html", public)

if __name__ == "__main__":
    main() # Call the main function




