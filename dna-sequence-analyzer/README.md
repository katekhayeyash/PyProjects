# 🧬 DNA Sequence Analyzer

A command-line bioinformatics tool written in Python that validates raw DNA sequences and performs core molecular biology analyses—including nucleotide composition, transcription, protein translation, and six-frame Open Reading Frame (ORF) detection.

## ✨ Features

- **Input Cleaning & Validation:** Automatically strips whitespace, converts input to uppercase, and validates that only standard DNA bases (`A`, `T`, `G`, `C`) are present.
- **Sequence Quality Control (QC):** Calculates total sequence length, GC content percentage, AT content percentage, and individual nucleotide frequencies.
- **Reverse Complement:** Generates the complementary DNA strand in reverse orientation.
- **Transcription & Translation:** Transcribes DNA to mRNA (`T` → `U`), displays codon triplets, and translates mRNA into amino acid chains using a standard genetic code table.
- **Codon Usage Analysis:** Counts the frequency of each triplet codon across the sequence.
- **Six-Frame ORF Detection:** Scans all three forward reading frames and all three reverse-complement reading frames for start (`ATG`) and stop (`TAA`, `TAG`, `TGA`) codons, translating detected ORFs into proteins.

## 🛠️ Tech Stack

- **Python 3.x**
- **termcolor** — For color-coded, structured terminal output

## 🚀 Installation & Usage

1. **Navigate to the project directory:**

   ```bash
   cd dna-sequence-analyzer
   ```

2. **Install the required dependency:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analyzer:**
   ```bash
   python main.py
   ```

## 💻 Example Usage

```text
============================================================
                 DNA SEQUENCE ANALYZER
============================================================

Enter DNA sequence: atg gcc att gta atg ggc cgc tga

✓ Valid DNA sequence.

============================================================
                    SEQUENCE QC
============================================================

Sequence: ATGGCCATTGTAATGGGCCGCTGA
Length: 24
GC%: 54.17%
AT%: 45.83%
```
