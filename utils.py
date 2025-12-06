# utils.py

def print_header(title: str) -> None:
    """
    Print a formatted header.
    """
    line = "=" * len(title)
    print(line)
    print(title)
    print(line)


def square_number(n: int) -> int:
    """
    Returns the square of a number.
    """
    return n * n
