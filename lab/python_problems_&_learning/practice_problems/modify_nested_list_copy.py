"""
Implement a function called modify_copy that:

1. Accepts a nested list.
2. Creates a shallow copy.
3. Appends the value 99 to the first nested list in the copy.
4. Appends the value 100 to the outer copy.
5. Returns the modified copy.

Example input: original = [[1, 2], [3, 4]]

Expected output: [[1, 2, 99], [3, 4], 100]
"""

from typing import Any


def modify_copy(original_list: list[Any]) -> list[Any]:
    if not original_list or not isinstance(original_list, list):  # noqa
        return []
    # note look up but intellisense for python for definitions and stuff. I don't think we are in pycharm any more - quote by the girl in the wizard of oz
    
    if len(original_list) > 0 and isinstance(original_list[0], list):
        list_shallow_copy = original_list.copy()
        print(list_shallow_copy)
        list_shallow_copy[0].append(99)
        list_shallow_copy.append(100)
        return list_shallow_copy

    return []
    
    


if __name__ == "__main__":
    print(modify_copy([[1, 2], [3, 4]]))
    print(modify_copy(1))