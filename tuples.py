t = ()
t1 = tuple()

sample = (1, 2, 3, 4, True, 6, 7.5, 8.123, 9 )

# tuple is immutable data structure, so we cannot change the values of the tuple
#sample[0] = 10  # This will raise a TypeError: 'tuple' object does not support item assignment
print(sample[0:2])  # Output: (1, 2)
print(sample[-3:-1])  # Output: (7.5, 8.123)

envs_list = ("dev", "qa", "stg", "prod")

print(dir(tuple))
"""

['count', 'index']

"""

sample = (1,2,3,4,5,6,5,7)
print(sample.count(5))  # Output: 2
print(sample.index(5))  # Output: 4

#Type casting
sample = (1,2,3,4,5,6,5,7)
sample_list = list(sample) 
print(type(sample_list), sample_list)  # Output: <class 'list'> [1, 2, 3, 4, 5, 6, 5, 7]




