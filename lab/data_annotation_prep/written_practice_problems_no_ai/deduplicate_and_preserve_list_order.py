"""Write a Python function that takes a list of integers and returns a new list containing only the unique values, preserving their original order."""

def de_deplicate_ordered_list(input_list: list[int]) -> list[int]:
    if not input_list:
        return []
    
    result: list[int] = []
    seen_ints: set[int] = set()

    for item in input_list:
        if item not in seen_ints:
            result.append(item)
            seen_ints.add(item)
    return result


if __name__ == "__main__":
    print(de_deplicate_ordered_list([4, 2, 4, 7, 2, 9, 7]))
    