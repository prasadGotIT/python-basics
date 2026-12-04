sample = "Hello , how are you ?"
sample_1 = "abc"
print(sample[0])  # Output: H

print(dir(str))

"""
['capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']
"""
print(sample.casefold())  # Output: hello , how are you ?
print(sample.center(50, "*"))  # Output: **********Hello , how are you ?**********

# Revese the string
print(sample[::-1])  # Output: ? uoy era woh , olleH
print(sample.split(" "))  # Output: ['Hello', ',', 'how', 'are', 'you', '?']
print("#" .join(sample.split(" ")))

# concatenation of strings
print("a" + "b")  # Output: ab