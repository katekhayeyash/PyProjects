from termcolor import cprint

# ============================================================
# DNA SEQUENCE ANALYZER
# ============================================================

cprint("\n" + "=" * 60, "cyan")
cprint("                 DNA SEQUENCE ANALYZER", "cyan", attrs=["bold"])
cprint("=" * 60, "cyan")


# ============================================================
# INPUT
# ============================================================

sequence = input("\nEnter DNA sequence: ")

# Remove spaces and convert to uppercase
sequence = sequence.replace(" ", "").upper()


# ============================================================
# SEQUENCE VALIDATION
# ============================================================


def validate_sequence(sequence):
    valid_bases = "ATGC"

    if len(sequence) == 0:
        return False

    for base in sequence:
        if base not in valid_bases:
            return False

    return True


if not validate_sequence(sequence):
    cprint("\n✗ Invalid DNA sequence.", "red", attrs=["bold"])
    print("Only A, T, G and C are allowed.")
    exit()

cprint("\n✓ Valid DNA sequence.", "green", attrs=["bold"])


# ============================================================
# SEQUENCE LENGTH
# ============================================================


def sequence_length(sequence):
    return len(sequence)


# ============================================================
# GC / AT PERCENTAGE
# ============================================================


def gc_percentage(sequence):
    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100


def at_percentage(sequence):
    at_count = sequence.count("A") + sequence.count("T")
    return (at_count / len(sequence)) * 100


# ============================================================
# NUCLEOTIDE FREQUENCY
# ============================================================


def nucleotide_frequency(sequence):
    frequency = {}

    for base in sequence:
        if base in frequency:
            frequency[base] += 1
        else:
            frequency[base] = 1

    return frequency


# ============================================================
# REVERSE COMPLEMENT
# ============================================================

complement = {"A": "T", "T": "A", "G": "C", "C": "G"}


def reverse_complement(sequence):
    result = ""

    for base in sequence:
        result += complement[base]

    return result[::-1]


# ============================================================
# TRANSCRIPTION
# ============================================================


def transcribe(sequence):
    return sequence.replace("T", "U")


# ============================================================
# CODON TABLE
# ============================================================

codon_table = {
    "UUU": "F",
    "UUC": "F",
    "UUA": "L",
    "UUG": "L",
    "UCU": "S",
    "UCC": "S",
    "UCA": "S",
    "UCG": "S",
    "UAU": "Y",
    "UAC": "Y",
    "UAA": "*",
    "UAG": "*",
    "UGU": "C",
    "UGC": "C",
    "UGA": "*",
    "UGG": "W",
    "CUU": "L",
    "CUC": "L",
    "CUA": "L",
    "CUG": "L",
    "CCU": "P",
    "CCC": "P",
    "CCA": "P",
    "CCG": "P",
    "CAU": "H",
    "CAC": "H",
    "CAA": "Q",
    "CAG": "Q",
    "CGU": "R",
    "CGC": "R",
    "CGA": "R",
    "CGG": "R",
    "AUU": "I",
    "AUC": "I",
    "AUA": "I",
    "AUG": "M",
    "ACU": "T",
    "ACC": "T",
    "ACA": "T",
    "ACG": "T",
    "AAU": "N",
    "AAC": "N",
    "AAA": "K",
    "AAG": "K",
    "AGU": "S",
    "AGC": "S",
    "AGA": "R",
    "AGG": "R",
    "GUU": "V",
    "GUC": "V",
    "GUA": "V",
    "GUG": "V",
    "GCU": "A",
    "GCC": "A",
    "GCA": "A",
    "GCG": "A",
    "GAU": "D",
    "GAC": "D",
    "GAA": "E",
    "GAG": "E",
    "GGU": "G",
    "GGC": "G",
    "GGA": "G",
    "GGG": "G",
}


# ============================================================
# PRINT CODONS
# ============================================================


def print_codons(rna):
    print("\nCodons:")

    for i in range(0, len(rna) - 2, 3):
        codon = rna[i : i + 3]

        print(codon, end=" ")

    print()


# ============================================================
# TRANSLATION
# ============================================================


def translate(rna):
    protein = ""

    for i in range(0, len(rna) - 2, 3):

        codon = rna[i : i + 3]

        amino_acid = codon_table[codon]

        if amino_acid == "*":
            break

        protein += amino_acid

    return protein


# ============================================================
# ORF DETECTION
# ============================================================

start_codon = "ATG"

stop_codons = ["TAA", "TAG", "TGA"]


def find_orfs(sequence):

    orfs = []

    # Check the three forward reading frames
    for frame in range(3):

        for i in range(frame, len(sequence) - 2, 3):

            codon = sequence[i : i + 3]

            if codon == start_codon:

                for j in range(i + 3, len(sequence) - 2, 3):

                    stop_codon = sequence[j : j + 3]

                    if stop_codon in stop_codons:

                        orf = sequence[i : j + 3]

                        orfs.append(orf)

                        break

    return orfs


# ============================================================
# ORF TRANSLATION
# ============================================================


def translate_orf(orf):

    rna = transcribe(orf)

    protein = translate(rna)

    return protein


# ============================================================
# CODON USAGE
# ============================================================


def codon_usage(sequence):

    counts = {}

    for i in range(0, len(sequence) - 2, 3):

        codon = sequence[i : i + 3]

        if codon in counts:
            counts[codon] += 1

        else:
            counts[codon] = 1

    return counts


# ============================================================
# SIX-FRAME ORF DETECTION
# ============================================================


def find_six_frame_orfs(sequence):

    # Forward strand
    forward_orfs = find_orfs(sequence)

    # Reverse complement strand
    reverse_sequence = reverse_complement(sequence)

    reverse_orfs = find_orfs(reverse_sequence)

    return forward_orfs, reverse_orfs


# ============================================================
# RUN ANALYSIS
# ============================================================

rna = transcribe(sequence)

protein = translate(rna)

orfs = find_orfs(sequence)

usage = codon_usage(sequence)

forward_orfs, reverse_orfs = find_six_frame_orfs(sequence)


# ============================================================
# RESULTS
# ============================================================

cprint("\n" + "=" * 60, "blue")
cprint("                    SEQUENCE QC", "blue", attrs=["bold"])
cprint("=" * 60, "blue")

print(f"\nSequence: {sequence}")

print(f"Length: {sequence_length(sequence)}")

print(f"GC%: {gc_percentage(sequence):.2f}%")

print(f"AT%: {at_percentage(sequence):.2f}%")


# ============================================================
# NUCLEOTIDE FREQUENCY
# ============================================================

cprint("\n" + "-" * 60, "yellow")
cprint("Nucleotide Frequency", "yellow", attrs=["bold"])
cprint("-" * 60, "yellow")

frequency = nucleotide_frequency(sequence)

for base in "ATGC":
    print(f"{base}: {frequency.get(base, 0)}")


# ============================================================
# REVERSE COMPLEMENT
# ============================================================

cprint("\n" + "-" * 60, "magenta")
cprint("Reverse Complement", "magenta", attrs=["bold"])
cprint("-" * 60, "magenta")

print(reverse_complement(sequence))


# ============================================================
# TRANSCRIPTION
# ============================================================

cprint("\n" + "-" * 60, "cyan")
cprint("Transcription", "cyan", attrs=["bold"])
cprint("-" * 60, "cyan")

print("DNA :", sequence)
print("RNA :", rna)


# ============================================================
# CODONS
# ============================================================

cprint("\n" + "-" * 60, "green")
cprint("Codons", "green", attrs=["bold"])
cprint("-" * 60, "green")

print_codons(rna)


# ============================================================
# TRANSLATION
# ============================================================

cprint("\n" + "-" * 60, "green")
cprint("Translation", "green", attrs=["bold"])
cprint("-" * 60, "green")

print("Protein:", protein)


# ============================================================
# ORFs
# ============================================================

cprint("\n" + "-" * 60, "red")
cprint("ORF Detection", "red", attrs=["bold"])
cprint("-" * 60, "red")

if len(orfs) == 0:

    print("No ORFs found.")

else:

    for index, orf in enumerate(orfs, start=1):

        print(f"\nORF {index}:")
        print("DNA:", orf)


# ============================================================
# ORF PROTEINS
# ============================================================

cprint("\n" + "-" * 60, "green")
cprint("ORF Translation", "green", attrs=["bold"])
cprint("-" * 60, "green")

if len(orfs) == 0:

    print("No ORF proteins found.")

else:

    for index, orf in enumerate(orfs, start=1):

        protein = translate_orf(orf)

        print(f"\nORF {index}")
        print("DNA    :", orf)
        print("Protein:", protein)


# ============================================================
# CODON USAGE
# ============================================================

cprint("\n" + "-" * 60, "yellow")
cprint("Codon Usage", "yellow", attrs=["bold"])
cprint("-" * 60, "yellow")

for codon, count in usage.items():

    print(f"{codon}: {count}")


# ============================================================
# SIX-FRAME ORF ANALYSIS
# ============================================================

cprint("\n" + "=" * 60, "cyan")
cprint("                 SIX-FRAME ORF ANALYSIS", "cyan", attrs=["bold"])
cprint("=" * 60, "cyan")


# Forward strand
cprint("\nForward Strand ORFs", "blue", attrs=["bold"])

if len(forward_orfs) == 0:

    print("No ORFs found.")

else:

    for index, orf in enumerate(forward_orfs, start=1):

        print(f"ORF {index}: {orf}")


# Reverse strand
cprint("\nReverse Complement ORFs", "magenta", attrs=["bold"])

if len(reverse_orfs) == 0:

    print("No ORFs found.")

else:

    for index, orf in enumerate(reverse_orfs, start=1):

        print(f"ORF {index}: {orf}")


# ============================================================
# COMPLETE
# ============================================================

cprint("\n" + "=" * 60, "green")
cprint("              ANALYSIS COMPLETE ✓", "green", attrs=["bold"])
cprint("=" * 60, "green")
