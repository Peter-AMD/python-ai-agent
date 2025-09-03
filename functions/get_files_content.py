import os
from google.genai import types

from config import CHARACTER_LIMIT
from functions.common_util import get_dirs


def get_file_content(working_directory, file_path):
    """Get file content, return string"""
    target_path, abs_working_dir = get_dirs(working_directory, file_path)

    if not target_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            file_content_string = f.read(CHARACTER_LIMIT)
            if os.path.getsize(target_path) > CHARACTER_LIMIT:
                file_content_string += f"[...File {file_path} truncated at {CHARACTER_LIMIT} characters]"
            return file_content_string
    except (OSError, IOError) as e:
        print(f"Error: {e}")


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the file content provided in the file_path parameter, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path in which we will be getting the content."
            )
        },
        required=['file_path']
    )
)