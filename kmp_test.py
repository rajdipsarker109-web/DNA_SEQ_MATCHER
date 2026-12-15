
# DNA PATTERN MATCHING USING KMP ALGORITHM

def build_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]

            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(dna, pattern):

    lps = build_lps(pattern)

    positions = []

    i = 0
    j = 0

    while i < len(dna):

        if dna[i] == pattern[j]:

            i += 1
            j += 1

        if j == len(pattern):

            positions.append(i - j)

            j = lps[j - 1]

        elif i < len(dna) and dna[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]

            else:
                i += 1

    return positions


# GET USER INPUT

dna = input("Enter DNA Sequence: ").upper()
pattern = input("Enter Search Pattern: ").upper()

# VALIDATE INPUT

valid_bases = "ATGC"

if not dna or not pattern:

    print("Error: Inputs cannot be empty.")

elif any(base not in valid_bases for base in dna):

    print("Error: Invalid DNA sequence.")

elif any(base not in valid_bases for base in pattern):

    print("Error: Invalid search pattern.")

else:

    positions = kmp_search(dna, pattern)

    print("\n========== KMP SEARCH RESULTS ==========")

    print("DNA Sequence:", dna)
    print("Search Pattern:", pattern)

    if positions:

        print("Pattern Found!")
        print("Total Occurrences:", len(positions))
        print("Matching Positions:", positions)

    else:

        print("Pattern Not Found!")

    print("========================================")
