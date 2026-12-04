servers = ["Server1", "Server2", "Server3"  , True, 5, 3.14]
print(type(servers), servers)  # Output: <class 'list'> ['Server1', 'Server2', 'Server3', True, 5, 3.14]
Server1 = servers[0]
print(Server1)  # Output: Server1

# slicing (start_index:end_index+1:step_size)
simple_slice = servers[1:4:1]
print(simple_slice)  # Output: ['Server2', 'Server3', True]

#negative indexing
last_server = servers[-1]
simple_slice = servers[-4:-1:1]
print(simple_slice)  # Output: ['Server3', True, 5]
print("length of servers list:", len(simple_slice))  # Output: length of servers list: 3

# list is a mutable data structure, so we can change the values of the list
#Mutable : Once defined, the values of a mutable data structure can be changed r modified. eg: list, set, dict
# Immutable : Once defined, the values of an immutable data structure cannot be changed or modified. eg: int, float, str, tuple

print("Before modification:", servers)  # Output: Before modification: ['Server1', 'Server2', 'Server3', True, 5, 3.14]
servers[-3] = "Server4"
print("After modification:", servers)  # Output: After modification: ['Server1', 'Server2', 'Server4', True, 5, 3.14]

print("List of Operations on List:", dir(servers))

"""
List of Operations on List: ['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
"""
servers = ["172.10.33.25", "172.10.33.26", True, 123, 1234.56, 1234.567, True]
print("Before modification:", servers)  # Output: Before modification: ['
servers.append(False)
print("After modification:", servers)  # Output: After modification: ['
servers.append(["a", "b", "c" ])
print("After append:", servers, len(servers))  # Output: After append: ['
servers.extend(["c", "d", "e"])
print("After extend:", servers, len(servers))  # Output: After extend: ['
print(servers.index(True))  # Output: 2
servers.insert(0, 12)
print(servers)  # Output: [12, '172.10.33.25', '172.10.33.26', True, 123, 1234.56, 1234.567, True]
servers.remove(True)
print("After removing True:", servers)  # Output: After removing True: [12, '172.10.33.25', '172.10.33.26', 123, 1234.56, 1234.567, False]
servers.reverse()
print("After reversing:", servers)  # Output: After reversing: [False, 1234.567, 1234.56, 123, '172.10.33.26', '172.10.33.25', 12]
servers = servers[::-1]
print("After reversing again:", servers)  # Output: After reversing again: [12, '172.10.33.25', '172.10.33.26', True, 123, 1234.56, 1234.567, True]

servers = [1,2,3,6,5,9,1,8,9]
servers_1 = sorted(servers)
print(servers, servers_1)  # Output: After sorting: [1, 1, 2, 3, 5, 6, 8, 9, 9]

servers = [ "172.10.33.25", "172.10.33.26", True , 123 , 1234.56 , 1234.567 , True]
servers_1 = servers.copy()
servers_1.remove(123)
print(servers, servers_1)  # Output: After removing 123 from servers_1: ['





