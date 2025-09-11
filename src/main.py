import os
import shutil

from generate_page import generate_page

def copy_folder_contents(directory, public):
    if os.path.exists(directory):
        os.chdir(directory)
    else:
        raise Exception("directory not found")
    if not os.path.exists(public):
        os.mkdir(public)

    directory_contents = os.listdir()
    for item in directory_contents:
        if os.path.isfile(f"{os.getcwd()}/{item}"):
            print(f"{item} copied")
            shutil.copy(item, public + f"/{item}")
        else:
            print(f"{item} folder created")
            os.mkdir(f"{public}/{item}")
            copy_folder_contents(f"{directory}/{item}", f"{public}/{item}")
    os.chdir("../")

def main():
    public = os.getcwd() + "/public"
    static = os.getcwd() + "/static"

    if os.path.exists(public):
        shutil.rmtree(public)

    copy_folder_contents(static, public)
    generate_page("content/index.md", "template.html", "public/index.html")

if __name__ == "__main__":
    main() # Call the main function




