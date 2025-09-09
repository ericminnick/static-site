import os
import shutil

def delete_directory_contents(directory):

    if os.path.exists(directory):
        os.chdir(directory)
        directory_contents = os.listdir()

        for item in directory_contents:
            if os.path.isfile(f"{os.getcwd()}/{item}"):
                print(f"{item} File Deleted")
                os.remove(item)
            else:
                delete_directory_contents(f"{os.getcwd()}/{item}")
                print(f"{item} directory deleted")
                shutil.rmtree(f"{os.getcwd()}")
    else:
        print(f"{directory} not found, skipping delete")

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
            os.mkdir(f"{public}/{item}")
            copy_folder_contents(f"{directory}/{item}", public)


def main():
    os.chdir("../")
    public = os.getcwd() + "/public"
    static = os.getcwd() + "/static"

    delete_directory_contents(public)
    copy_folder_contents(static, public)

if __name__ == "__main__":
    main() # Call the main function




