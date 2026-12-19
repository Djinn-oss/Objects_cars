COLOR_CODES = {
    "black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9,
}


def value(colors):
    first_digit = COLOR_CODES[colors[0].lower()]
    second_digit = COLOR_CODES[colors[1].lower()]
    return first_digit * 10 + second_digit


# Example usage:
print(value(["brown", "green"]))  # Output: 15
print(value(["brown", "green", "violet"]))  # Output: 15

