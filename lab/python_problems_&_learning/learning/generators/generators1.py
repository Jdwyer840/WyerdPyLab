# What are generators?
# Consider a regular function

def get_numbers_list():
    return [0, 1, 2]  # entire list

# VS

# A generator funciton which creates a generator object
def get_numbers_generator():
    print("Starting")
    yield 0

    print("Middle") # will not run until the second iteration or call
    yield 1

    yield 2
    print("")

def get_records_generator():
    # A generator can produce records individually vs having a list load all at once
    # potentially eating memory with a very large list
    for i in range(10000000):
        yield i

def process_record(record: int) -> int:
    # just an example method for the generators lesson
    return record + 1

def save_record(record: int) -> None:
    # just an example function i threw in to make me look less like a lost developer.
    pass

def execute_process_records():
    # Generators can process one record at a time without loading the entire list.
    
    for record in get_records_generator():
        save_record(process_record(record))


    


if __name__ == "__main__":
    numbers = get_numbers_generator()
    print(numbers)  # Gives us the generator object at 0x...> (some memory address) 
    # we can use next to retrieve the next number in the sequence
    print(next(numbers)) # call and prints "Starting", reaches yield 0, pauses, and returns 0
    print(next(numbers))
    print(list(numbers)) # will return the rest of the steps. the list cast will cause the generator to advance through all the remaining steps
                        # we can use set(), sum(), etc.

