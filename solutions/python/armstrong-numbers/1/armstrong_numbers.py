def is_armstrong_number(number):
    count = 0
    total = 0
    gg = number 
    while gg > 0:
        count += 1
        gg //= 10

    gg = number
    for i in range(0, count):
        digit = gg % 10
        total += digit**count
        gg //= 10

    return total == number
    pass
