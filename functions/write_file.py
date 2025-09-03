import os
from google.genai import types

from functions.common_util import get_dirs


def write_file(working_directory, file_path, content):
    """Function to overwrite a file"""

    abs_target_path, abs_working_directory = get_dirs(
        working_directory, file_path)

    # check if target path is inside the working directory given by args
    if not abs_target_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # check if the file_path given by args is a directory, added check if path exists
    if os.path.exists(abs_target_path) and os.path.isdir(abs_target_path):
        return f"Error: Cannot write as {file_path} is a directory"

    # check if path exists and is not a directory, we'll create the directories so we can add the file later
    if not os.path.exists(abs_target_path) and not os.path.isdir(abs_target_path):
        try:
            dir_name = os.path.dirname(abs_target_path)
            os.makedirs(name=dir_name, exist_ok=True)
        except (OSError) as e:
            return f"Error: Can't create directories, {e}"

    # the actual code for writing to the file
    try:
        with open(abs_target_path, "w", encoding="utf-8") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except (IOError, OSError) as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to a file indicated in the file_path parameter. If file already exists, it will overwrite the content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the file we are going to be working on."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String content to be written to the file."
            )
        },
        required=['file_path', 'content']
    )
)