"""NO RUNNING FIRST JAKE ;)

Trace this snippet carefully in your head and write down the exact output printed by both print statements (and a 1-sentence explanation of why):
"""

def transform_items(data, bucket=[]):
    for i in range(len(data)):
        if data[i] % 2 == 0:
            bucket.append(data[i] // 2)
        else:
            data.append(data[i] * 2)
    return bucket

nums = [1, 2, 3]
res1 = transform_items(nums)
res2 = transform_items([4])
print("nums:", nums)
print("res2:", res2)

"""
I need to read carefully, I thought bucket was appended to in the else block, so this is wrong. 

Answer:
res1
1 -> [2] # 1 * 2
2 -> [2, 1] # 2 // 2 = 1
3 -> [2, 1, 6]

res2
4 -> [2, 1, 6, 2]
Output:
[1, 2, 3]
[2, 1, 6, 2]

List, "nums", is not altered and so keeps its original value and since transform_items uses an empty list as a default parameter, res1, res2, and the method's bucket lists all point to the same object in memory and thus share updated insertions.
"""