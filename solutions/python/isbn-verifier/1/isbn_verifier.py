def is_valid(isbn):
    number = isbn.replace("-", "")
    length = len(number)

    if length != 10:
        return False

    if not number[:9].isdigit():
        return False

    if not (number[9].isdigit() or number[9] == "X"):
        return False

    total_sum = 0

    for char in number:
        if char == "X":
            digit = 10
        else:
            digit = int(char)

        total_sum += digit * length
        length -= 1

    return total_sum % 11 == 0