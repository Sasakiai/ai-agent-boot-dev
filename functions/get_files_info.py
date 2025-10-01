import os


def build_dir_info(dir_path: str) -> str:
    try:
        dir_info: list[str] = []

        for entity in os.listdir(dir_path):
            entity_path = os.path.join(dir_path, entity)
            file_size = os.path.getsize(entity_path)
            is_dir = os.path.isdir(entity_path)

            dir_info.append(f"- {entity}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(dir_info)
    except Exception as e:
        return f"Error listing files: {e}"


def get_files_info(working_directory: str, directory: str = "."):
    full_path = os.path.abspath(os.path.join(working_directory, directory))

    if working_directory not in full_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    return build_dir_info(full_path)
