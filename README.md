
# DNA Sequence Matcher and Analyzer

## Project Overview

DNA Sequence Matcher and Analyzer is a Python-based application designed to analyze DNA sequences and search for specific patterns using the Knuth-Morris-Pratt (KMP) algorithm.

The project demonstrates Python programming, modular programming, string processing, algorithms, file handling, and basic bioinformatics concepts.

## Features

- Manual DNA sequence input
- Import DNA sequences from text files
- DNA sequence validation (A, T, G, C)
- Efficient pattern searching using the KMP algorithm
- Detection of overlapping pattern matches
- Individual DNA base counting
- DNA base percentage calculation
- GC content analysis
- AT content analysis
- Complementary DNA generation
- Reverse complement generation
- DNA region extraction
- Statistical summary
- Export analysis reports to text files

## Technologies Used

- Python 3
- Visual Studio Code
- KMP String Matching Algorithm
- Python File Handling
- Modular Programming

## DNA Base Pairing Rules

| DNA Base | Complement |
|----------|------------|
| A        | T          |
| T        | A          |
| G        | C          |
| C        | G          |

## Project Structure

DNA_Sequence_Matcher/
│
├── data/
│   └── sample_dna.txt
│
├── reports/
│   ├── roy.txt
│   ├── dna_analysis_report.txt
│   └── module_test.txt
│
├── tests/
│   ├── dynamic_report.py
│   ├── file_read_test.py
│   └── file_write_test.py
│
├── docs/
│
├── main.py
├── main_before_modular.py
├── main_backup.py
├── dna_analysis.py
├── kmp.py
├── file_handler.py
├── README.md
├── requirements.txt
│
└── .venv/

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Activate the virtual environment if it is not already active.
4. Run the following command:

python main.py

5. Follow the instructions displayed in the terminal.

## Sample DNA Sequence

ATGCGATCGATCGGCTA

## Future Improvements

- Graphical user interface using Tkinter
- DNA visualization and charts
- Improved sequence analysis
- Additional biological sequence tools
- More automated testing

## Author

Student Project

## Project Status

Core DNA analysis, KMP searching, modular programming, file import, and report export implemented and tested.
