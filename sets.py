sample = set()
sample_1 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
print(type(sample), sample)  # Output: <class 'set'> set()
print(type(sample_1), sample_1)  # Output: <class 'set'> {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

# Sets are unordered collection of unique elements. Sets are mutable, meaning you can change their contents. However, the elements in a set must be immutable (e.g., numbers, strings, tuples). Sets do not allow duplicate elements.
# Sets removes duplicates and stores unique values

print(dir(set))
"""
['add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update']
"""