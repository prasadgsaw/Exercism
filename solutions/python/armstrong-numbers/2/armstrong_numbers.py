def is_armstrong_number(number):
    # [missing-function-docstring]
    number_string = str(number)
    power = len(number_string)
    total = 0
    for num in number_string:
        total += int(num) ** power
    
    return (total == number)