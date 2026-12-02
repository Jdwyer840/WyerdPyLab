# Write a function that accepts a string and returns the first character that appears exactly once.

"""
Aim for O(n) time complexity.

Don't use .count() inside a loop.

Preserve the original character order.

NOTE: ChatGPT gave me the damn run around about a single iteration solution, but gave me a 
IMO: less clean solution with two iterations. Luckily, I figured it was not going to give me that and I was right LOL
There may be one, but we wanted O(n) only and this passes. Maybe I'll look into a better olution in the future.

"""


# My 2nd solution with a dict
def find_first_nonrepeating_char_in_word_dict(word: str) -> str | None:
    if not word:
        return None

    char_count_dict: dict[str, int] = {}
    for char in word:
        char_count_dict[char] = char_count_dict.get(char, 0) + 1

    for char in char_count_dict:  # We don't need keys()
         if char_count_dict[char] == 1:
             return char
             

# My 1st solution with a set
def find_first_nonrepeating_char_in_word_set(word: str) -> str | None:
    char_set: set[str] = set()
    dup_char_set: set[str] = set()
    first_non_repeating: str | None = None

    for c in word:
        if c in char_set:
            dup_char_set.add(c)

        char_set.add(c)

    for c in word:
        if c not in dup_char_set:
            first_non_repeating = c
            break
    
    return first_non_repeating
    


if __name__ == "__main__":
    print(find_first_nonrepeating_char_in_word_set("aabbcc"))
    print(find_first_nonrepeating_char_in_word_set("bbiirdd"))
    print(find_first_nonrepeating_char_in_word_set("xxy"))
    print(find_first_nonrepeating_char_in_word_set(""))

