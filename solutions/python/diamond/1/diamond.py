def rows(letter):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    n = alphabet.index(letter.upper())
    result = []

    for i in range(n + 1):
        outer = " " * (n - i)
        if i == 0:
            result.append(outer + "A" + outer)
        else:
            inner = " " * (2 * i - 1)
            char = alphabet[i]
            result.append(outer + char + inner + char + outer)

    return result + result[-2::-1]


