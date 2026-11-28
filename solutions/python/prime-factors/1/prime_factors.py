def factors(value):
    divisor = 2
    factors_list = []
    while value > 1:
        if value % divisor == 0:
            factors_list.append(divisor)
            value = value // divisor
        else:
            divisor += 1
    return factors_list