import os


def write_file(working_directory: str, file_path: str, content: str):
    fp = os.path.join(working_directory, file_path)
    wd_abs = os.path.abspath(working_directory)
    fp_abs = os.path.abspath(fp)

    if not fp_abs.startswith(wd_abs):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        mkdir_path = os.path.dirname(fp_abs)
        if not os.path.exists(mkdir_path):
            os.makedirs(mkdir_path)
    except Exception as e:
        return f"Error while creating missing directory: {e}"

    try:
        with open(fp_abs, "w") as f:
            _ = f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error when writing content: {e}"


if __name__ == "__main__":
    print(write_file("calculator", "test/lorem.txt", "wait, this isn't lorem ipsum"))
