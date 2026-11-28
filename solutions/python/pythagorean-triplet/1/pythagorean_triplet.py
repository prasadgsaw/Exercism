from math import gcd

def triplets_with_sum(number):
    triplets = []

    for m in range(2, int((number / 2) ** 0.5) + 1):
        for n in range(1, m):
            if (m - n) % 2 == 1 and gcd(m, n) == 1:
                denominator = 2 * m * (m + n)

                if number % denominator == 0:
                    k = number // denominator

                    a = k * (m ** 2 - n ** 2)
                    b = k * (2 * m * n)
                    c = k * (m ** 2 + n ** 2)

                    triplets.append(sorted([a, b, c]))

    return sorted(triplets)