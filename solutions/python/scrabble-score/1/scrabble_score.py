def score(word):
    one_point = "aeioulnrst"
    two_points = "dg"
    three_points = "bcmp"
    four_points = "fhvwy"
    five_points = "k"
    eight_points = "jx"
    ten_points = "qz"

    total = 0

    for char in word.lower():
        if char in one_point:
            total += 1
        elif char in two_points:
            total += 2
        elif char in three_points:
            total += 3
        elif char in four_points:
            total += 4
        elif char in five_points:
            total += 5
        elif char in eight_points:
            total += 8
        elif char in ten_points:
            total += 10
    return total    