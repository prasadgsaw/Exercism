class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        cleaned_number = self.card_num.replace(" ", "")

        if len(cleaned_number) < 2 or not cleaned_number.isdigit():
            return False

        total = 0
        digits = [int(d) for d in cleaned_number]

        odd_numbers = digits[-2::-2]
        even_numbers = digits[-1::-2]

        multiplied_list = [
            num * 2 if num * 2 <= 9 else (num * 2) - 9
            for num in odd_numbers
        ]

        for i in multiplied_list + even_numbers:
            total += i

        return total % 10 == 0