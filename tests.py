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


if __name__ == "__main__":
    test_files_info()
