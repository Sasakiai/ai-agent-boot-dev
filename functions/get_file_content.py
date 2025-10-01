import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str):
    full_path: str = os.path.join(working_directory, file_path)
    wd_abs: str = os.path.abspath(working_directory)
    fp_abs: str = os.path.abspath(full_path)

    if not fp_abs.startswith(wd_abs):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(fp_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    return read_file(fp_abs)


def read_file(file_path: str):
    file_content = ""

    try:
        with open(file_path, "r") as f:
            file_content = f.read()

            if len(file_content) > MAX_CHARS:
                file_content = f'{file_content[:MAX_CHARS]} [...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content
    except Exception as e:
        return f"Error when reading file content: {e}"


if __name__ == "__main__":
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
