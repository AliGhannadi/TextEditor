# Simple Text Editor with Python
#

import os


def get_script_dir():
    return os.path.dirname(__file__)


def build_full_path(file_name: str) -> str:
    return os.path.join(get_script_dir(), file_name)


def file_name_input():
    file_name = input("Please enter the file name: ").strip()
    if file_name == '':
        raise SystemExit("You must enter filename.")
    if not file_name.endswith('.txt'):
        file_name += '.txt'
    return file_name


def ensure_file(full_path: str):
    try:
        if os.path.exists(full_path):
            with open(full_path, "r") as f:
                content = f.read()
            print("Content of file:")
            print(content)
        else:
            with open(full_path, 'w') as f:
                f.write("")
            print(
                f"{os.path.basename(full_path)} created at {os.path.abspath(full_path)}")
    except OSError as e:
        print(f"Error: could not access {full_path}. Details: {e}")
        raise


def main():
    file_name = file_name_input()
    full_file_path = build_full_path(file_name)
    print('\n Enter your text below. Type "SAVE" to save and exit.\n')

    try:
        ensure_file(full_file_path)
    except OSError:
        return

    while True:
        user_input = input(" ")
        if user_input.strip().upper() == "SAVE":
            break
        with open(full_file_path, 'a') as f:
            f.write(user_input + "\n")


if __name__ == "__main__":
    main()
