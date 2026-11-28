def translate(text):
    translated_words = []

    for word in text.split():
        if word.startswith(("a", "e", "i", "o", "u")) or word.startswith(("xr", "yt")):
            translated_words.append(word + "ay")
        else:
            i = 0

            while i < len(word):
                if word[i] in "aeiou":
                    break
                if word[i] == "y" and i > 0:
                    break
                if word[i:i+2] == "qu":
                    i += 2
                    break
                i += 1

            translated_words.append(word[i:] + word[:i] + "ay")

    return " ".join(translated_words)