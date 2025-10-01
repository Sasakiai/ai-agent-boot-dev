import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites to a file in the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to write a file to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that gets written to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory: str, file_path: str, content: str):
    wd_abs = os.path.abspath(working_directory)
    fp_abs = os.path.abspath(os.path.join(working_directory, file_path))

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
