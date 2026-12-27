def rebase(input_base: int, digits: list[int], output_base: int) -> list[int]:
    # 1. Валидация оснований систем счисления
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if output_base < 2:
        raise ValueError("output base must be >= 2")

    # 2. Валидация цифр и перевод из исходной системы в десятичную (по схеме Горнера)
    decimal_value = 0
    for digit in digits:
        if not (0 <= digit < input_base):
            raise ValueError("all digits must satisfy 0 <= d < input base")
        decimal_value = decimal_value * input_base + digit

    # 3. Обработка особого случая, если число равно 0 (или список digits пуст)
    if decimal_value == 0:
        return [0]

    # 4. Перевод из десятичной системы в целевую (деление с остатком)
    output_digits = []
    while decimal_value > 0:
        decimal_value, remainder = divmod(decimal_value, output_base)
        output_digits.append(remainder)

    # Возвращаем список в правильном порядке (от старших разрядов к младшим)
    return output_digits[::-1]
