sample = ["server1", "server2", "server3", "server4"]
ele = 0
while ele < len(sample):
    print(sample[ele])
    ele += 1

# In membership operators, we can use the 'in' keyword to check if an element exists in a list or not. For example:
print("server1" in sample)  # Output: True

for ele in sample:
    print(ele)

for ele in range(len(sample)):
    ele1 = sample[ele]
    print(ele , ele1)

for val in enumerate(sample):
    print(val)

# tuple unpacking
a ,b = (1, 2)
print(a, b)  # Output: 1 2

for ele in sample:
    if ele == "server2":
        print("Found server2, breaking the loop.")
        break
    print(ele)

ele = 0
while ele < len(sample):
    if sample[ele] == "server3":
        print("Found server3, continuing to next iteration.")
        ele += 1
        continue
    print(sample[ele])
    ele += 1

# while loop can be used we know when to end.
# for loop can be used when we don't know when to end.