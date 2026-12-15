
# ==========================================================
# DNA SEQUENCE MATCHER AND ANALYZER
# Lesson 18: Integrated Application with Report Export
# ==========================================================


# STEP 1: BUILD LPS ARRAY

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


# STEP 2: KMP SEARCH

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


# STEP 3: APPLICATION START

print("========================================")
print("       DNA SEQUENCE MATCHER")
print("========================================")

print("\nChoose DNA Input Method:")
print("M - Manual DNA Input")
print("F - Read DNA From File")

choice = input("\nEnter your choice (M/F): ").strip().upper()

dna = ""

if choice == "M":

    dna = input("\nEnter DNA Sequence: ").strip().upper()

elif choice == "F":

    filename = input(
        "\nEnter file name (press Enter for sample_dna.txt): "
    ).strip()

    if not filename:
        filename = "data/sample_dna.txt"

    try:

        with open(filename, "r") as file:
            dna = file.read().strip().upper()

        print("\nDNA sequence successfully loaded from file!")
        print("File Name:", filename)

    except FileNotFoundError:

        print("\nError: File not found.")

    except OSError:

        print("\nError: Unable to read the file.")

else:

    print("\nError: Invalid input choice.")


# STEP 4: DNA VALIDATION

valid_bases = "ATGC"

if not dna:

    print("\nError: DNA sequence is empty.")

elif any(base not in valid_bases for base in dna):

    print("\nError: Invalid DNA sequence.")
    print("Please use only A, T, G, and C.")

else:

    print("\nDNA sequence is valid!")

    # STEP 5: OPTIONAL PATTERN SEARCH

    pattern = input(
        "\nEnter Search Pattern (optional): "
    ).strip().upper()

    positions = []
    search_status = ""

    if not pattern:

        search_status = "Pattern search skipped."

    elif any(base not in valid_bases for base in pattern):

        search_status = "Invalid search pattern."

    elif len(pattern) > len(dna):

        search_status = "Pattern not found: pattern is longer than DNA."

    else:

        positions = kmp_search(dna, pattern)

        if positions:
            search_status = "Pattern found!"

        else:
            search_status = "Pattern not found!"

    print("\n========== KMP SEARCH RESULTS ==========")

    print(search_status)

    if pattern and all(base in valid_bases for base in pattern):

        print("Search Pattern:", pattern)

        if positions:

            print("Total Occurrences:", len(positions))
            print("Matching Positions:", positions)

    # STEP 6: DNA BASE COUNTING

    a_count = dna.count("A")
    t_count = dna.count("T")
    g_count = dna.count("G")
    c_count = dna.count("C")

    total_bases = len(dna)

    print("\n========== DNA BASE COUNTING ==========")

    print("Adenine (A) Count:", a_count)
    print("Thymine (T) Count:", t_count)
    print("Guanine (G) Count:", g_count)
    print("Cytosine (C) Count:", c_count)
    print("Total DNA Bases:", total_bases)

    # STEP 7: BASE PERCENTAGES

    a_percentage = (a_count / total_bases) * 100
    t_percentage = (t_count / total_bases) * 100
    g_percentage = (g_count / total_bases) * 100
    c_percentage = (c_count / total_bases) * 100

    print("\n========== DNA BASE PERCENTAGES ==========")

    print("A Percentage: {:.2f}%".format(a_percentage))
    print("T Percentage: {:.2f}%".format(t_percentage))
    print("G Percentage: {:.2f}%".format(g_percentage))
    print("C Percentage: {:.2f}%".format(c_percentage))

    # STEP 8: GC AND AT CONTENT

    gc_count = g_count + c_count
    at_count = a_count + t_count

    gc_content = (gc_count / total_bases) * 100
    at_content = (at_count / total_bases) * 100

    print("\n========== GC CONTENT ANALYSIS ==========")

    print("Total GC Bases:", gc_count)
    print("GC Content: {:.2f}%".format(gc_content))

    print("\n========== AT CONTENT ANALYSIS ==========")

    print("Total AT Bases:", at_count)
    print("AT Content: {:.2f}%".format(at_content))

    # STEP 9: COMPLEMENTARY DNA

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

    print("\n========== COMPLEMENTARY DNA ==========")

    print("Original DNA:", dna)
    print("Complementary DNA:", complement)

    # STEP 10: REVERSE COMPLEMENT

    reverse_complement = complement[::-1]

    print("\n========== REVERSE COMPLEMENT ==========")

    print("Original DNA:", dna)
    print("Reverse Complement:", reverse_complement)

    # STEP 11: DNA REGION EXTRACTION

    print("\n========== DNA REGION EXTRACTION ==========")

    extracted_dna = ""
    region_message = "No region extracted."

    try:

        start = int(input("Enter starting index: "))
        end = int(input("Enter ending index: "))

        if start < 0 or end < 0:

            region_message = "Index cannot be negative."
            print("Error:", region_message)

        elif start >= end:

            region_message = "Ending index must be greater than starting index."
            print("Error:", region_message)

        elif start >= total_bases or end > total_bases:

            region_message = "Index is outside the DNA sequence."
            print("Error:", region_message)

        else:

            extracted_dna = dna[start:end]

            region_message = "Extracted DNA Region: " + extracted_dna

            print(region_message)
            print("Extracted Region Length:", len(extracted_dna))

    except ValueError:

        region_message = "Invalid integer indexes."
        print("Error:", region_message)

    # STEP 12: STATISTICAL SUMMARY

    print("\n========== DNA STATISTICAL SUMMARY ==========")

    print("DNA Sequence:", dna)
    print("Sequence Length:", total_bases)

    print("Adenine:", a_count)
    print("Thymine:", t_count)
    print("Guanine:", g_count)
    print("Cytosine:", c_count)

    print("AT Content: {:.2f}%".format(at_content))
    print("GC Content: {:.2f}%".format(gc_content))

    print("Total Base Percentage: {:.2f}%".format(
        a_percentage + t_percentage + g_percentage + c_percentage
    ))

    # STEP 13: GENERATE REPORT

    report = f"""
DNA ANALYSIS REPORT
========================================

ORIGINAL DNA SEQUENCE
----------------------------------------

DNA Sequence: {dna}
Sequence Length: {total_bases}


DNA BASE COUNTING
----------------------------------------

Adenine (A): {a_count}
Thymine (T): {t_count}
Guanine (G): {g_count}
Cytosine (C): {c_count}


DNA BASE PERCENTAGES
----------------------------------------

A Percentage: {a_percentage:.2f}%
T Percentage: {t_percentage:.2f}%
G Percentage: {g_percentage:.2f}%
C Percentage: {c_percentage:.2f}%


GC AND AT CONTENT
----------------------------------------

GC Content: {gc_content:.2f}%
AT Content: {at_content:.2f}%


COMPLEMENTARY DNA
----------------------------------------

{complement}


REVERSE COMPLEMENT
----------------------------------------

{reverse_complement}


KMP PATTERN SEARCH
----------------------------------------

Search Pattern: {pattern if pattern else "Not provided"}
Search Result: {search_status}
Total Occurrences: {len(positions)}
Matching Positions: {positions}


DNA REGION EXTRACTION
----------------------------------------

{region_message}
Extracted Region: {extracted_dna if extracted_dna else "Not available"}


DNA Analysis Completed Successfully!
========================================
"""

    # STEP 14: ASK TO SAVE REPORT

    print("\n========================================")
    print("       SAVE DNA ANALYSIS REPORT?")
    print("========================================")

    save_choice = input("Do you want to save the report? (Y/N): ").strip().upper()

    if save_choice == "Y":

        filename = input(
            "Enter report file name (press Enter for default): "
        ).strip()

        if not filename:
            filename = "reports/dna_analysis_report.txt"

        if not filename.lower().endswith(".txt"):
            filename += ".txt"

        try:

            with open(filename, "w") as file:
                file.write(report)

            print("\nReport saved successfully!")
            print("File Name:", filename)

        except OSError:

            print("\nError: Unable to save the report.")

    elif save_choice == "N":

        print("\nReport was not saved.")

    else:

        print("\nInvalid choice. Report was not saved.")

    print("\nDNA Analysis Completed Successfully!")
    print("========================================")
