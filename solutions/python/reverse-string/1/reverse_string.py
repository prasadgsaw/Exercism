def reverse(text):
    new_text = ""
    i = len(text)
    for word in range(len(text)):
        new_text += text[i-1]
        i -= 1
    return new_text