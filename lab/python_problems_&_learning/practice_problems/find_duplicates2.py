
"""
    You're given a list of words. Write a function that returns a dictionary containing each word and the number of times it appears.
    However, the dictionary should only contain words that appear more than once.
"""
  #Example:
  #  words = ["apple", "banana", "apple", "orange", "banana", "apple", "grape"]

  # Expected Output:
  # {
  #    "apple": 3,
  #    "banana": 2
  #}

from typing import Dict, List

def count_duplicates(words: List[str]) -> Dict[str, int]:
    duplicates_count: Dict[str, int] = {}
    duplicates_dict: Dict[str, int] = {}

    for word in words:
        duplicates_count[word] = duplicates_count.get(word, 0) + 1
        if duplicates_count.get(word, 0) > 1:
            duplicates_dict[word] = duplicates_count.get(word, 0)

    return duplicates_dict

"""
    CHATGPT's Answer O(n) + O(n) = O(n), which can be cleaner looking and should be 
    totally ok to do in an interview.

    def count_duplicates(words: List[str]) -> Dict[str, int]:
    word_counts: Dict[str, int] = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    return {
        word: count
        for word, count in word_counts.items()
        if count > 1
    }

    Mine is just O(n), but requires more lookups
"""
        
    

if __name__ == 'main':
    duplicates_result_dict = count_duplicates(["apples", "apples", "banana", "apples", "orange", "pear", "oranges"])
    print(duplicates_result_dict)

    