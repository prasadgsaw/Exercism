def abbreviate(phrase):
    abb = ""
    phrase = phrase.replace("-", " ").replace("_", " ")

    for word in phrase.split():
        abb += word[0].upper()

    return abb