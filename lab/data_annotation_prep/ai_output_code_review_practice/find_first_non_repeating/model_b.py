def find_first_non_repeating_B(s: str) -> str:
    lower_s = s.lower()
    for ch in lower_s:
        ch_count = lower_s.count(ch)
        if ch_count == 1:
            return ch
    return ""