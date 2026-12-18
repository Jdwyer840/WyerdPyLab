
"""
    tasks = {
    "deploy": ["test", "build"],
    "test": ["build"],
    "build": ["lint"],
}
    # Expected output: ["lint", "build", "test", "deploy"]
"""




def build_dependency_order(deps: dict): # dependencies
    # Fuck this question. JK, i know i can figure this out. I need practical questions that will be asked in an interview and I want to prepped before january.
    sorted_deps = []
    stack = []
    visited = set()

    for dep in deps:
        stack.append(dep)

        current = stack[-1]
        if current in visited:
            stack.pop()

        prereqs = deps.get(current, [])
        for req in prereqs:
            stack.append(req)
        




if __name__ == "__main__":
    print(build_dependency_order({
                "deploy": ["test", "build"],
                "test": ["build"],
                "build": ["lint"],
            }))


    print("FUCK")

"""
Write a Python function build_dependency_order(tasks: dict[str, list[str]]) -> list[str] that takes a dictionary mapping each task name to a list of prerequisite task names that must complete before it.

Strict Requirements

1. Valid execution order: Return a list of all task names such that every prerequisite appears before any task that depends on it.
2. Deterministic tie-breaking: Whenever multiple tasks are ready to run at the same time (all their prerequisites are satisfied), always pick the lexicographically smallest (alphabetical) task name first.
3. Include implicit tasks: A prerequisite listed inside a dependency list might not appear as a top-level key in tasks—include it automatically with zero prerequisites.
4. Cycle detection & immutability: If a circular dependency exists (e.g., A -> B -> A or A -> A), raise a ValueError. Do not mutate the input tasks dictionary or its lists.

EXAMPLE:
tasks = {
    "deploy": ["test", "build"],
    "test": ["build"],
    "build": ["lint"],
}
# Expected output: ["lint", "build", "test", "deploy"]

"""