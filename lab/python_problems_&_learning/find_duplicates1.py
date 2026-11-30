from typing import List


"""
    * Identify the bug(s) or inefficiencies in the AI's solution, and provide an improved implementation. Explain why your implementation is better.
"""

def find_duplicates_inefficient(numbers: List[int]) -> List[int]:
    duplicates: List[int] = []
    for number in numbers:
        if numbers.count(number) > 1:
            duplicates.append(number)

    return duplicates


def find_duplicates_improved(numbers: List[int]) -> List[int]:
    duplicates: List[int] = []
    seen: set[int] = set()
    duplicate_set: set[int] = set()
    
    for number in numbers:
        if number in seen and number not in duplicate_set:
            duplicate_set.add(number)
            duplicates.append(number)

        seen.add(number)

    return duplicates

    

if __name__ == "__main__":
	print(find_duplicates_inefficient([1, 2, 3, 4, 5, 1, 2, 3]))
	print(find_duplicates_improved([1, 2, 3, 4, 5, 1, 2, 3]))

    # The AI's solution is both inefficient and has a 
    # logic bug, as it only checks if count > 1, 
    # leaving opportunity for duplicates in the duplicate list.
    # This also gives a O(n^2) Time complexity. 
    # My code solves this using sets with O(1) look up and ensuring we only get 
    # one instance  of the duplicate in the duplicates list