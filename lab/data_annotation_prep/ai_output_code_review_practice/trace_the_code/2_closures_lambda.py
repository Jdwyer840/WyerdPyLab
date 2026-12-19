funcs = []
for i in range(3):
    funcs.append(lambda x=i: i + x)

results = []
for fn in funcs:
    try:
        results.append(fn())
    finally:
        results.append(-1)

print(results)


"""My answer: (Wrong)
[0, -1, 2, -1, 4, -1]
When the lambda function is appended to funcs, lambda x=i: i + x, x equals i each time, so per iteration x is 0, then 1, then 2, and so i + x is 0 + 0, 1+1, and 2+2 respectively and because we call the function on each iteration and append to results in a try - finally block where we append -1 in the finally, we get -1 inbetween the result of each function call

Actual output is [2, -1, 3, -1, 4, -1]
This is because of the nature of closeures. i is part of the function and not actually evaulated in the first for loop.
Since i has no value when the function is actually called, python actually looks upward in the closure to find that the stored value for i is the last value it was in the loop, 2.


Better said by Gemini:


Why i Equals 2 Every Time (Python's Late-Binding Closure Rule)

1. x=i binds early (at function definition): Because x=i is a default argument, Python evaluates i at the moment each lambda is created—so the three functions store x = 0, x = 1, and x = 2.
2. i inside the body (i + x) binds late (at function call time): Because i is not a default argument, Python looks up the variable i in the enclosing scope when fn() is actually called—after the for i in range(3): loop has already finished, leaving i = 2!
	• Call 1 (x = 0): 2 + 0 = 2 -> finally appends -1
	• Call 2 (x = 1): 2 + 1 = 3 -> finally appends -1
	• Call 3 (x = 2): 2 + 2 = 4 -> finally appends -1
That's the classic Python closure gotcha—whenever you're auditing AI code that builds callbacks or lambdas inside a for loop, always check whether loop variables are captured via default arguments (x=i) or referenced directly in the body!

"""