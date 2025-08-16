import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_work_dir = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(os.path.join(working_directory, directory))

    if not absolute_path.startswith(abs_work_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'

    try:
        listing = os.listdir(absolute_path)
        file_info = []
        for item in listing:
            item_path = os.path.join(absolute_path, item)
            is_file = os.path.isfile(item_path)
            file_info.append(
                f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={not is_file}"
            )
    except Exception as e:
        return f"Error: {e}"

    return "\n".join(file_info)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        },
    ),
)
