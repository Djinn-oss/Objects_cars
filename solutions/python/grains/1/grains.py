def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    
    grains = 1
    for _ in range(number - 1):
        grains = grains * 2
        
    return grains


def total():
    total_grains = 0
    for i in range(1, 65):
        total_grains = total_grains + square(i)
        
    return total_grains

