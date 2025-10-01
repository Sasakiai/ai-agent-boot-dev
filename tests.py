from functions.write_file import write_file
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info


def test_files_info():
    test_cases = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
    ]

    for test in test_cases:
        print(f"Results for '{test[1]}' directory:")
        print(get_files_info(*test))
        print()


def test_file_content():
    test_cases = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    for test in test_cases:
        print(get_file_content(*test))


def test_write_file():
    test_cases = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    for test in test_cases:
        print(write_file(*test))


if __name__ == "__main__":
    # test_files_info()
    # test_file_content()
    test_write_file()
