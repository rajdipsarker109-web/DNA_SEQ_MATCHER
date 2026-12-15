
# ==========================================
# DNA ANALYSIS MODULE
# ==========================================

def count_bases(dna):

    return {
        "A": dna.count("A"),
        "T": dna.count("T"),
        "G": dna.count("G"),
        "C": dna.count("C")
    }


def calculate_gc_content(dna):

    if not dna:
        return 0

    gc_count = dna.count("G") + dna.count("C")

    return (gc_count / len(dna)) * 100


def calculate_at_content(dna):

    if not dna:
        return 0

    at_count = dna.count("A") + dna.count("T")

    return (at_count / len(dna)) * 100


def generate_complement(dna):

    complement = ""

    for base in dna:

        if base == "A":
            complement += "T"

        elif base == "T":
            complement += "A"

        elif base == "G":
            complement += "C"

        elif base == "C":
            complement += "G"

    return complement


def generate_reverse_complement(dna):

    complement = generate_complement(dna)

    return complement[::-1]
