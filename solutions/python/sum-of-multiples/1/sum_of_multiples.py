def sum_of_multiples(limit, multiples):
    factors = []
    for factor in multiples:
        if factor == 0:
            continue
        i = 1
        multiple = factor * i
        while multiple < limit:
            factors.append(multiple)
            i += 1
            multiple = factor * i
    total = 0

    for numbers in set(factors):
        total += numbers

    return total