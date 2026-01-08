def read_fasta(file_path):
 with open(file_path, "r") as f:
     return "".join(line.strip() for line in f if not line.startswith(">"))

def reverse_complement(seq):
 comp = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
 return "".join(comp[b] for b in reversed(seq))

def find_reverse_palindromes(sequence):
 results = []
 n = len(sequence)

 for i in range(n):
     for length in range(4, 13):
         if i + length <= n:
             sub = sequence[i:i+length]
             if sub == reverse_complement(sub):
                 results.append((i + 1, length))
 return results

if __name__ == "__main__":
 dna = "TCAATGCATGCGGGTCTATATGCAT"  # example sequence
 palindromes = find_reverse_palindromes(dna)

 for pos, length in palindromes:
     print(pos, length)
