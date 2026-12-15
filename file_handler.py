
# ==========================================
# FILE HANDLING MODULE
# ==========================================

def read_dna_file(filename):

    try:

        with open(filename, "r") as file:
            dna = file.read().strip().upper()

        return dna

    except FileNotFoundError:

        print("Error: File not found. Please check the file name.")
        return None


def save_report(filename, report):

    try:

        with open(filename, "w") as file:
            file.write(report)

        print("\nReport successfully saved!")
        print("File Name:", filename)

        return True

    except OSError:

        print("Error: Unable to save the report.")
        return False
