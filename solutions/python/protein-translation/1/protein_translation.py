codon = {
    "AUG": "Methionine",
    "UUU": "Phenylalanine",
    "UUC": "Phenylalanine",
    "UUA": "Leucine",
    "UUG": "Leucine",
    "UCU": "Serine",
    "UCC": "Serine",
    "UCA": "Serine",
    "UCG": "Serine",
    "UAU": "Tyrosine",
    "UAC": "Tyrosine",
    "UGU": "Cysteine",
    "UGC": "Cysteine",
    "UGG": "Tryptophan", "UAA": "STOP", "UAG": "STOP","UGA": "STOP"
}

def proteins(strand):
    protien_name = []
    for i in range(0,len(strand),3):
        amino = strand[i:i+3]
        if amino in codon:
            if codon[amino] != "STOP":
                protien_name.append(codon[amino])
            else:
                break
    return protien_name