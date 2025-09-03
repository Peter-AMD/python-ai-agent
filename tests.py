from functions.get_files_info import get_files_info
from functions.get_files_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file

def main():
    """main function"""
    test_run_python()

def test_file_info():
    """Test for get_files_info functions"""
    test_args = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../")
    ]

    for args in test_args:
        working_dir, to_dir = args
        calc_files_info = get_files_info(working_dir, to_dir)

        title_string = ""
        if to_dir == ".":
            title_string = "current"
        else:
            title_string = to_dir

        print(f"Result for {title_string} directory:")
        print(calc_files_info)

def test_file_content():
    """Test cases for getting file contents"""
    test_args = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
        ("calculator", "one_char.txt")
    ]

    for args in test_args:
        working_dir, to_dir = args
        print(get_file_content(working_dir, to_dir))

def test_write_file():
    """Test cases for writing to a file"""
    test_args = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/test/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    for arg in test_args:
        working_dir, target_dir, content = arg
        print(write_file(working_dir, target_dir, content))

def test_run_python():
    """Test cases for run_python.py file"""
    test_args = [
        ("calculator", "main.py", []),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py", []),
        ("calculator", "../main.py", []),
        ("calculator", "nonexistent.py", []),

    ]

    for arg in test_args:
        working_dir, target_path, additional_arg = arg

        print(run_python_file(working_dir, target_path, additional_arg))

if __name__ == "__main__":
    main()
