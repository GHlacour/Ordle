#!/usr/bin/env python3
"""
Filter Danish words from a TSV file.

This script extracts words from the second column of a TSV file,
filters for 5-letter Danish words, removes duplicates, and saves to a text file.

Usage:
    python filter_tsv_danish_words.py input.tsv output.txt

Example:
    python filter_tsv_danish_words.py cor1.5.1.0.tsv danish_words.txt
"""

import sys
import re
from collections import Counter

# Danish alphabet: a-z, æ, ø, å
DANISH_LETTERS_PATTERN = re.compile(r'^[a-zæøåA-ZÆØÅ]+$')


def has_triple_letter(word):
    """Check if any letter appears 3 or more times in the word."""
    counts = Counter(word.lower())
    return any(count >= 3 for count in counts.values())


def filter_danish_words(input_path, output_path):
    """Extract 5-letter Danish words from TSV file and save to output."""
    
    words = []
    
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                # Skip empty lines
                if not line.strip():
                    continue
                
                # Split TSV line by tabs
                parts = line.strip().split('\t')
                
                # Check if we have at least 2 columns
                if len(parts) < 2:
                    print(f"Warning: Line {line_num} has fewer than 2 columns, skipping")
                    continue
                
                # Get the word from the second column
                word = parts[1].strip()
                
                # Skip empty words
                if not word:
                    continue
                
                # Check if it's exactly 5 letters
                if len(word) != 5:
                    continue
                
                # Check if it contains only Danish letters
                if not DANISH_LETTERS_PATTERN.match(word):
                    continue
                
                # Check if it has any letter repeated 3 or more times
                if has_triple_letter(word):
                    continue
                
                words.append(word.lower())
        
        # Remove duplicates while preserving order
        seen = set()
        unique_words = []
        for word in words:
            if word not in seen:
                seen.add(word)
                unique_words.append(word)
        
        # Sort alphabetically
        unique_words.sort()
        
        # Write to output file
        with open(output_path, 'w', encoding='utf-8') as f:
            for word in unique_words:
                f.write(word + '\n')
        
        print(f"✓ Success!")
        print(f"  Input:  {input_path}")
        print(f"  Output: {output_path}")
        print(f"  Words read from column 2: {len(words)}")
        print(f"  Duplicate words removed: {len(words) - len(unique_words)}")
        print(f"  Final count: {len(unique_words)} unique 5-letter Danish words")
        
        # Show some sample words
        if len(unique_words) > 0:
            sample_size = min(10, len(unique_words))
            print(f"\n  Sample words: {', '.join(unique_words[:sample_size])}")
        
        return len(unique_words)
        
    except FileNotFoundError:
        print(f"✗ Error: Input file '{input_path}' not found.")
        return 0
    except Exception as e:
        print(f"✗ Error: {e}")
        return 0


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python filter_tsv_danish_words.py input.tsv output.txt")
        print("\nExample:")
        print("  python filter_tsv_danish_words.py cor1.5.1.0.tsv danish_words.txt")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    count = filter_danish_words(input_file, output_file)
    
    if count > 0:
        print(f"\n📝 Your filtered word list is ready at: {output_file}")
        print(f"📊 It contains {count} unique 5-letter Danish words.")
