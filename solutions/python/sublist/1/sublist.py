SUBLIST = "SUBLIST"
SUPERLIST = "SUPERLIST"
EQUAL = "EQUAL"
UNEQUAL = "UNEQUAL"


def sublist(list_one, list_two):
    if list_one == list_two:
        return EQUAL
    if is_sublist(list_one, list_two):
        return SUBLIST
    if is_sublist(list_two, list_one):
        return SUPERLIST
    return UNEQUAL


def is_sublist(small, large):
    if not small:
        return True
    if len(small) > len(large):
        return False

    step = len(small)
    return any(
        large[i : i + step] == small for i in range(len(large) - step + 1)
    )

