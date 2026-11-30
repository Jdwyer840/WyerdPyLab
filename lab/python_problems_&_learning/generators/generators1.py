# What are generators?
# Consider a regular function

def get_numbers():
    return [0, 1, 2]  # entire list

# VS

# A generator funciton which creates a generator object
def get_numbers():
    yield 0
    yield 1
    yield 2


if __name__ == "__main__":
    numbers = get_numbers()
    print(numbers)  # Gives us the generator object at 0x...> (some memory address) 
    # we can use next to retrieve the next number in the sequence
    print(next(numbers))