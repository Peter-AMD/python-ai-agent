import os
import subprocess
from google.genai import types

from functions.common_util import get_dirs


def run_python_file(working_directory, file_path, args=[]):
    target_path, working_dir = get_dirs(working_directory, file_path)

    # path not in working directory
    if not target_path.startswith(working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    # path is a directory
    if os.path.isdir(target_path):
        return f'Error: {file_path} is a directory'

    # path doesn't exist
    if not os.path.exists(target_path):
        return f'Error: File "{file_path}" not found.'

    # path is not a python file
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        command = ["python", target_path] + args
        completed_process = subprocess.run(
            command, timeout=30, capture_output=True, text=True, check=False, cwd=working_dir)
        output = []

        if completed_process.stdout:
            output.append(f'STDOUT: {completed_process.stdout}')
        # error in process
        if completed_process.stderr:
            output.append(f'STDERR: {completed_process.stderr}')
        # process returned a non-zero code
        if not completed_process.returncode == 0:
            output.append(
                f'\nProcess exited with code {completed_process.returncode}')

        # success process
        return "\n".join(output) if output else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the python file provided in file_path path together with args if provided. Constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the python file in which we should run."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional argument to pass when running the python file",
                ),
                description="Optional argument, if provided will be used as argument to the command of running the python file."
            )
        },
        required=['file_path']
    ),
)
