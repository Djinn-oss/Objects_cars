def is_valid(isbn: str) -> bool:
    cleaned = isbn.replace("-", "")
    if len(cleaned) != 10:
        return False

    if not cleaned[:9].isdigit():
        return False

    last = cleaned[9]
    if last == "X":
        last_val = 10
    elif last.isdigit():
        last_val = int(last)
    else:
        return False

    total = sum(int(ch) * (10 - idx) for idx, ch in enumerate(cleaned[:9]))
    total += last_val

    return total % 11 == 0

