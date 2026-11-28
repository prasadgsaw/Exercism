def prime(number):
    if number < 1:
        raise ValueError("there is no zeroth prime")

    candidate = 2
    prime_count = 0

    while prime_count < number:
        is_prime = True

        for divisor in range(2, int(candidate ** 0.5) + 1):
            if candidate % divisor == 0:
                is_prime = False
                break

        if is_prime:
            prime_count += 1

        if prime_count < number:
            if candidate == 2:
                candidate = 3
            else:
                candidate += 2

    return candidate    