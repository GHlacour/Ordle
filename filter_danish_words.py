#!/usr/bin/env python3
"""
Filter Danish Word List
=======================

Filters a list of words to only include:
- Exactly 5 characters long
- Only contain Danish letters (a-z, æ, ø, å)
- No numbers, special characters, or spaces
- No letters repeated 3 or more times (e.g., "øøøøh" is excluded)
- Converts to lowercase

Usage:
    python filter_danish_words.py input.txt output.txt

Example:
    python filter_danish_words.py raw_danish_words.txt words.txt
"""

import sys
import re
from collections import Counter

# Danish alphabet: 26 standard letters + æ, ø, å = 29 characters
DANISH_PATTERN = re.compile(r'^[a-zæøåA-ZÆØÅ]{5}$')


def has_triple_letter(word):
    """Check if any letter appears 3 or more times in the word."""
    counts = Counter(word.lower())
    return any(count >= 3 for count in counts.values())


def is_valid_danish_word(word):
    """Check if a word is a valid 5-letter Danish word without triple letters."""
    return DANISH_PATTERN.match(word) and not has_triple_letter(word)


def filter_word_list(input_path, output_path):
    """Filter a word list and save cleaned version."""
    
    filtered_words = []
    
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            for line in f:
                # Strip whitespace and normalize
                word = line.strip()
                
                # Skip empty lines
                if not word:
                    continue
                
                # Check validity
                if is_valid_danish_word(word):
                    # Convert to lowercase
                    filtered_words.append(word.lower())
        
        # Remove duplicates while preserving order
        seen = set()
        unique_words = []
        for word in filtered_words:
            if word not in seen:
                seen.add(word)
                unique_words.append(word)
        
        # Sort alphabetically (optional - remove if you want to keep original order)
        unique_words.sort()
        
        # Write to output file
        with open(output_path, 'w', encoding='utf-8') as f:
            for word in unique_words:
                f.write(word + '\n')
        
        # Count stats
        total_read = len(filtered_words)
        triple_removed = 0
        
        print(f"✓ Success!")
        print(f"  Input:  {input_path}")
        print(f"  Output: {output_path}")
        print(f"  Words read:    {total_read}")
        print(f"  Duplicates removed: {len(filtered_words) - len(unique_words)}")
        print(f"  Final count:  {len(unique_words)} words")
        
        return len(unique_words)
        
    except FileNotFoundError:
        print(f"✗ Error: Input file '{input_path}' not found.")
        return 0
    except Exception as e:
        print(f"✗ Error: {e}")
        return 0


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python filter_danish_words.py input.txt output.txt")
        print("\nExample:")
        print("  python filter_danish_words.py raw_danish_words.txt words.txt")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    count = filter_word_list(input_file, output_file)
    
    if count > 0:
        print(f"\n📝 Your filtered word list is ready at: {output_file}")
        print(f"📊 It contains {count} unique 5-letter Danish words.")
        print("\nNext steps:")
        print("1. Copy the words from " + output_file + " to words.txt")
        print("2. Or uncomment loadWordList() in script.js and rename " + output_file + " to words.txt")
