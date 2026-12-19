from collections import Counter

def find_first_non_repeating_A(s: str) -> str:
    counts = Counter(s.lower())
    for ch in s:
        if counts[ch.lower()] == 1:
            return ch
    return ""