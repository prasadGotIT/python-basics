def func_name():
    print("Hello, World!")
func_name()  # Output: Hello, World!

def multiply(a, b):
    return a * b

result = multiply(5, 3)
print(result)  # Output: 15

def mult(a , b , *args , **kwargs):
# *args -> pass any no of positional arguments
# **kwargs -> pass any no of keyword arguments
    print(f"a:{a}, b:{b}, args:{args}, kwargs:{kwargs}")
    return a * b
result = mult('3.0', 3, 4, 5, 6, 7, c=8, d=9)
print(result)  # Output: a: 3.0 , b: 3 args:(4, 5, 6, 7) kwargs:{'c': 8, 'd': 9} and result: 9.0

"""
When we specify data type in function but if we give different data type when passing the values what happen
"""
def abc(a:int, b:float) -> float:
    return a + b
print(abc(3, 4.5))  # Output: 7.5
