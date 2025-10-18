def to_rna(dna_strand):
    rnastrand=""
    for letter in dna_strand:
        if letter=="G":
            rnastrand=rnastrand+"C"
        elif letter=="C":
            rnastrand=rnastrand+"G"
        elif letter=="T":
            rnastrand=rnastrand+"A"
        else:
            rnastrand=rnastrand+"U"
    return rnastrand

dna_strand=input("Enter DNA strand: ")
if not all(nucleotide in "GCTA" for nucleotide in dna_strand):
    print("Invalid DNA strand")
else:
    print(to_rna(dna_strand))