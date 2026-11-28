def is_isogram(phrase):
    text = phrase.lower().replace("-","").replace(" ","")
    unique_letters = set(text)

    return len(text) == len(unique_letters)    