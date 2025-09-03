import os

def get_dirs(working_directory, target_path):
    """Get directories, return a tuple of abs target path and abs working dir"""
    abs_working_dir = os.path.abspath(working_directory)
    target_path = os.path.abspath(
        os.path.join(working_directory, target_path))

    return target_path, abs_working_dir