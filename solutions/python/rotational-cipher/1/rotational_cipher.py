lower_case = "abcdefghijklmnopqrstuvwxyz"
upper_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def rotate(text, key):
    replaced_text = ""
    for char in text:
        if char in lower_case:
            position = lower_case.index(char)
            replaced_text += lower_case[(position + key)%26]
        elif char in upper_case:
            position = upper_case.index(char)
            replaced_text += upper_case[(position + key)%26]
        else:
            replaced_text += char
    
    return replaced_text