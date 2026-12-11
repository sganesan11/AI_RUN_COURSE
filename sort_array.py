def sort_numbers(numbers: list[float]) -> list[float]:
    """Return a sorted copy of the numbers."""
    return sorted(numbers)


def main() -> None:
    user_input = input("Enter numbers separated by spaces: ").strip()

    if not user_input:
        print("Please enter at least one number.")
        return

    try:
        numbers = [float(value) for value in user_input.split()]
    except ValueError:
        print("Invalid input. Please enter only numbers.")
        return

    print("Sorted numbers:", *sort_numbers(numbers))


if __name__ == "__main__":
    main()
