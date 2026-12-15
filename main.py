
# ==========================================================
# DNA SEQUENCE MATCHER AND ANALYZER
# Lesson 21: Modular Programming
# ==========================================================

# Import our three custom modules

import dna_analysis
import kmp
import file_handler


# STEP 1: APPLICATION START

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
        "\nEnter file name (press Enter for data/sample_dna.txt): "
    ).strip()

    if not filename:
        filename = "data/sample_dna.txt"

    dna = file_handler.read_dna_file(filename)

    if dna is not None:
        print("\nDNA sequence successfully loaded from file!")
        print("File Name:", filename)

else:

    print("\nError: Invalid input choice.")


# STEP 2: DNA VALIDATION

valid_bases = "ATGC"

if not dna:

    print("\nError: DNA sequence is empty.")

elif any(base not in valid_bases for base in dna):

    print("\nError: Invalid DNA sequence.")
    print("Please use only A, T, G, and C.")

else:

    print("\nDNA sequence is valid!")

    # STEP 3: OPTIONAL KMP PATTERN SEARCH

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

        positions = kmp.kmp_search(dna, pattern)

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

    # STEP 4: DNA BASE COUNTING

    base_counts = dna_analysis.count_bases(dna)

    a_count = base_counts["A"]
    t_count = base_counts["T"]
    g_count = base_counts["G"]
    c_count = base_counts["C"]

    total_bases = len(dna)

    print("\n========== DNA BASE COUNTING ==========")

    print("Adenine (A) Count:", a_count)
    print("Thymine (T) Count:", t_count)
    print("Guanine (G) Count:", g_count)
    print("Cytosine (C) Count:", c_count)
    print("Total DNA Bases:", total_bases)

    # STEP 5: BASE PERCENTAGES

    a_percentage = (a_count / total_bases) * 100
    t_percentage = (t_count / total_bases) * 100
    g_percentage = (g_count / total_bases) * 100
    c_percentage = (c_count / total_bases) * 100

    print("\n========== DNA BASE PERCENTAGES ==========")

    print("A Percentage: {:.2f}%".format(a_percentage))
    print("T Percentage: {:.2f}%".format(t_percentage))
    print("G Percentage: {:.2f}%".format(g_percentage))
    print("C Percentage: {:.2f}%".format(c_percentage))

    # STEP 6: GC AND AT CONTENT

    gc_content = dna_analysis.calculate_gc_content(dna)
    at_content = dna_analysis.calculate_at_content(dna)

    gc_count = g_count + c_count
    at_count = a_count + t_count

    print("\n========== GC CONTENT ANALYSIS ==========")

    print("Total GC Bases:", gc_count)
    print("GC Content: {:.2f}%".format(gc_content))

    print("\n========== AT CONTENT ANALYSIS ==========")

    print("Total AT Bases:", at_count)
    print("AT Content: {:.2f}%".format(at_content))

    # STEP 7: COMPLEMENTARY DNA

    complement = dna_analysis.generate_complement(dna)

    print("\n========== COMPLEMENTARY DNA ==========")

    print("Original DNA:", dna)
    print("Complementary DNA:", complement)

    # STEP 8: REVERSE COMPLEMENT

    reverse_complement = dna_analysis.generate_reverse_complement(dna)

    print("\n========== REVERSE COMPLEMENT ==========")

    print("Original DNA:", dna)
    print("Reverse Complement:", reverse_complement)

    # STEP 9: DNA REGION EXTRACTION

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

    # STEP 10: STATISTICAL SUMMARY

    print("\n========== DNA STATISTICAL SUMMARY ==========")

    print("DNA Sequence:", dna)
    print("Sequence Length:", total_bases)

    print("Adenine:", a_count)
    print("Thymine:", t_count)
    print("Guanine:", g_count)
    print("Cytosine:", c_count)

    print("AT Content: {:.2f}%".format(at_content))
    print("GC Content: {:.2f}%".format(gc_content))

    total_percentage = (
        a_percentage + t_percentage + g_percentage + c_percentage
    )

    print("Total Base Percentage: {:.2f}%".format(total_percentage))

    # STEP 11: GENERATE REPORT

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

    # STEP 12: SAVE REPORT

    print("\n========================================")
    print("       SAVE DNA ANALYSIS REPORT?")
    print("========================================")

    save_choice = input(
        "Do you want to save the report? (Y/N): "
    ).strip().upper()

    if save_choice == "Y":

        filename = input(
            "Enter report file name (press Enter for default): "
        ).strip()

        if not filename:
            filename = "reports/dna_analysis_report.txt"

        if not filename.lower().endswith(".txt"):
            filename += ".txt"

        file_handler.save_report(filename, report)

    elif save_choice == "N":

        print("\nReport was not saved.")

    else:

        print("\nInvalid choice. Report was not saved.")

    print("\nDNA Analysis Completed Successfully!")
    print("========================================")
