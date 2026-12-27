def garden_operations(ope_nb: int) -> None:
    if (ope_nb == 0):
        nb = int("abc")
        print(nb)
    elif (ope_nb == 1):
        nb_z = int(ope_nb / 0)
        print(nb_z)
    elif (ope_nb == 2):
        files = open("/non/existent/file")
        print(files)
    elif (ope_nb == 3):
        txt: str = "42" + ope_nb
        print(txt)


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for n in (0, 1, 2, 3, 4):
        print(f"Testing operation {n}...")
        try:
            garden_operations(n)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as error:
            print(f"Caught {error.__class__.__name__}: {error}")
        else:
            print("Operation completed successfully")
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
