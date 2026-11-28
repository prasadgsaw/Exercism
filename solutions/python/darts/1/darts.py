import math

def score(x, y):
    distance = math.sqrt(pow(x, 2) + pow(y, 2))
    score = 0
    if distance <= 1:
        score = 10
    elif distance <= 5:
        score = 5
    elif distance <= 10:
        score = 1
    elif distance > 10:
        score = 0
    return score