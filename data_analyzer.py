# data_analyzer.py

import sys
from utils import print_header, square_number


def parse_args(argv):
    """
    Parse command line arguments.
    Example:
        python data_analyzer.py "1,2,3,4"
    """
    if len(argv) < 2:
        print("Usage: python data_analyzer.py \"1,2,3,4\"")
        sys.exit(1)

    numbers_str = argv[1]        # string variable
    parts = numbers_str.split(",")
    numbers = []

    for p in parts:
        p = p.strip()
        number = int(p)          # string → int casting
        numbers.append(number)

    return numbers


def analyze_numbers(numbers):
    """
    Demonstrate data structures, loops, and conditionals.
    """
    total = 0
    details = {
        "count": len(numbers),
        "evens": [],
        "odds": []
    }

    # Extra required data structures
    fruits = ["apple", "banana", "cherry"]     # list
    coords = (10, 20)                          # tuple

    print("\nExample list:", fruits)
    print("Example tuple:", coords)

    for index, value in enumerate(numbers):
        print(f"\nIndex {index} → Value {value}")
        print("id(value) =", id(value))        # built-in id()

        total += value

        if value % 2 == 0:
            details["evens"].append(value)
            print(f"{value} is even")
        elif value % 2 == 1:
            details["odds"].append(value)
            print(f"{value} is odd")
        else:
            print("Unexpected value")

    average = total / details["count"] if details["count"] else 0
    summary = (total, average)                 # tuple

    print("\nSummary (total, average):", summary)

    return details, summary


def demo_range():
    print("\nrange() demonstration:")
    for i in range(3):
        print("range index:", i)


def demo_while(numbers):
    print("\nwhile loop demonstration:")
    i = 0
    while i < len(numbers):
        squared = square_number(numbers[i])
        print(f"{numbers[i]} squared → {squared}")
        i += 1


def main(argv):
    print_header("Python Fundamentals Project")

    numbers = parse_args(argv)
    print("\nNumbers provided:", numbers)

    details, summary = analyze_numbers(numbers)
    print("\nDetails dictionary:", details)

    demo_range()
    demo_while(numbers)


if __name__ == "__main__":
    main(sys.argv)
