d = {}
d_1 = dict()

# Dictionaryes are key-value pair data structure, where each key is unique and maps to a value. Dictionaries are mutable, meaning you can change their contents.
# Dictionaries are unordered, meaning that the order of the key-value pairs is not guaranteed to be preserved. However, starting from Python 3.7, dictionaries maintain the insertion order of items.
# Also known as hash maps

sample = { 'a' : 1, 'b' : 2, 'c' : 3, 'd' : 4, 'e' : 5, 'f' : 6, 'g' : 7, 'h' : 8, 'i' : 9 }
print(sample['a'])  # Output: 1
print(sample.get('b'))  # Output: 2

# Dictinaries are mutable data structure, so we can change the values of the dictionary
sample['a'] = 10
print(sample['a'])  # Output: 10

# keys in dictionaries , once defined, cannot be changed or modified. However, the values associated with those keys can be changed or modified.
print(dir(dict))
"""
['clear', 'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']
"""
print(sample.keys())  # Output: dict_keys(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i'])
print(sample.values())  # Output: dict_values([10, 2, 3, 4, 5, 6, 7, 8, 9])
print(sample.items())  # Output: dict_items([('a', 10), ('b', 2), ('c', 3), ('d', 4), ('e', 5), ('f', 6), ('g', 7), ('h', 8), ('i', 9)])

sample_list = [(( 'a' , 'b'), 1), ('b',2)]

#type casting
sample_dict = dict(sample_list)
print(type(sample_dict), sample_dict)  # Output: <class 'dict'> {'a': 'b', 1: ('b', 2)}
