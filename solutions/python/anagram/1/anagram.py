def find_anagrams(word, candidates):
    result = []
    for candidate in candidates:
        if sorted(word.lower()) == sorted(candidate.lower()) and word.lower() != candidate.lower():
            result.append(candidate)

    return result