alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
    'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
    's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

def is_pangram(sentence):
    sentence = sentence.lower()
    sentence_letters = set(sentence)
    alphabet_set = set(alphabets)

    return alphabet_set.issubset(sentence_letters)
