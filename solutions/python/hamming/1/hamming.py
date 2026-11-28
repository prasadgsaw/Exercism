def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
        raise ValueError("Strands must be of equal length.")
    hamming = 0
    for num in range(len(strand_a)):
        if strand_a[num] != strand_b[num]:
            hamming += 1
    return hamming