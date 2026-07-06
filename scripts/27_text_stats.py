#!/usr/bin/env python3
"""Day 27: Text readability statistics"""

import re
import sys

def readability(text):
    sentences = re.split(r"[.!?]+", text)
    sentences = [s.strip() for s in sentences if s.strip()]
    words = text.split()
    chars = len(text)
    
    avg_words_per_sent = len(words) / max(len(sentences), 1)
    avg_chars_per_word = sum(len(w) for w in words) / max(len(words), 1)
    
    # Simple readability score (lower = easier)
    score = avg_words_per_sent * 0.5 + avg_chars_per_word * 2
    
    level = "Easy" if score < 10 else "Medium" if score < 15 else "Hard"
    
    return {
        "Characters": chars,
        "Words": len(words),
        "Sentences": len(sentences),
        "Avg words/sent": f"{avg_words_per_sent:.1f}",
        "Avg chars/word": f"{avg_chars_per_word:.1f}",
        "Difficulty": f"{level} ({score:.1f})",
    }

if __name__ == "__main__":
    text = sys.stdin.read() if not sys.argv[1:] else open(sys.argv[1]).read()
    for k, v in readability(text).items():
        print(f"  {k:20} {v}")
