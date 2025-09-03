import os
from google.genai import types

from functions.common_util import get_dirs


def get_files_info(working_directory, directory="."):
    """Getting files information"""

    target_dir, abs_working_dir = get_dirs(working_directory, directory)

    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    try:
        dir_contents = os.listdir(target_dir)
        string_contents = ""
        for content in dir_contents:
            content_path = os.path.join(target_dir, content)
            content_size = os.path.getsize(content_path)

            to_add = f"- {content}: file_size={content_size} bytes, is_dir={os.path.isdir(content_path)}"

            string_contents += to_add + "\n"

        return string_contents

    except OSError as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
