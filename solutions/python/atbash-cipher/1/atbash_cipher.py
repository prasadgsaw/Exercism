alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
    'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
    's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

def encode(plain_text):
    reversed_alphabets = []
    length = len(alphabets)

    for i in range(length):
        reversed_alphabets.append(alphabets[length - 1 - i])

    encoded = ""

    for char in plain_text.lower():
        if char in alphabets:
            encoded += reversed_alphabets[alphabets.index(char)]
        elif char.isdigit():
            encoded += char

    result = ""
    for i in range(len(encoded)):
        result += encoded[i]

        if (i + 1) % 5 == 0 and i != len(encoded) - 1:
            result += " "

    return result

def decode(ciphered_text):
    decoded = ""

    for char in ciphered_text.lower():
        if char in alphabets:
            decoded += alphabets[25 - alphabets.index(char)]
        elif char.isdigit():
            decoded += char

    return decoded
