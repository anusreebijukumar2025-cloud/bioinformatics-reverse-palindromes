# Reverse Palindromic DNA Sequences

## Overview
This project identifies reverse palindromic sequences in DNA that are recognized by restriction enzymes. A reverse palindromic sequence is one that is identical to its reverse complement.

## Problem Statement
Given a DNA sequence (≤ 1000 bp) in FASTA format:
- Identify all reverse palindromic substrings
- Consider lengths between 4 and 12 nucleotides
- Output the 1-based starting position and length of each palindrome
- Visualize the distribution of palindrome lengths

## Methodology
1. Parse the FASTA sequence
2. Generate substrings of length 4–12
3. Compute reverse complements
4. Compare substrings with their reverse complements
5. Record palindromic positions and lengths

## Visualization
A histogram is used to show the frequency distribution of reverse palindromic sequence lengths.

## Technologies Used
- Python 3
- Matplotlib

## How to Run
```bash
python palindrome.py
