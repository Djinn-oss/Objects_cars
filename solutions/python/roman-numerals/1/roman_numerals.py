roman_dict = {
    "M": 1000,
    "CM": 900,
    "D": 500,
    "CD": 400,
    "C": 100,
    "XC": 90,
    "L": 50,
    "XL": 40,
    "X": 10,
    "IX": 9,
    "V": 5,
    "IV": 4,
    "I": 1,
}

def roman(number):
    text = ""
    for key, value in roman_dict.items():
        while number >= roman_dict[key]:
            number -= value
            text += key

    return text

print(roman(1004))
