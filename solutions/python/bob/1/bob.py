def response(hey_bob):
    response = ""
    if len(hey_bob.strip()) == 0:
        response = "Fine. Be that way!"
    elif hey_bob.strip().isupper() and hey_bob.endswith("?"):
        response = "Calm down, I know what I'm doing!"
    elif hey_bob.strip().isupper():
        response = "Whoa, chill out!"
    elif hey_bob.strip().endswith("?"):
        response = "Sure."
    else:
        response = "Whatever."
    return response