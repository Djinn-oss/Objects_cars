import math


def classify(number: int) -> str:
    """Classify a positive integer as perfect, abundant, or deficient."""
    if not isinstance(number, int) or isinstance(number, bool) or number < 1:
        raise ValueError("Classification is only possible for positive integers.")

    if number == 1:
        return "deficient"

    aliquot_sum = 1
    limit = math.isqrt(number)

    for divisor in range(2, limit + 1):
        if number % divisor == 0:
            aliquot_sum += divisor
            paired = number // divisor
            if paired != divisor:
                aliquot_sum += paired

    if aliquot_sum == number:
        return "perfect"
    if aliquot_sum > number:
        return "abundant"
    return "deficient"
