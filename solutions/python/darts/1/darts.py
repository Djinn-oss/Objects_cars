def score(x: float, y: float) -> int:
    dist_sq = x * x + y * y
    if dist_sq <= 1:
        return 10
    if dist_sq <= 25:
        return 5
    if dist_sq <= 100:
        return 1
    return 0
