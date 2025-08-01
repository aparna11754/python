n :int = 5

name : str = "Harry"

def sum(a:int, b:int)->int:
    return a+b

print(sum(2,4))

from typing import List, Dict, Tuple, Union

# list of integer
numbers: List[int] = [1,3,3,4,5,6,6,6,7,7]
print(numbers)

# Tuple of a string and an integer
person: Tuple[str, int] = ("Alice", 100)
print(person)

# Dictionary with string key and the integer value
score : Dict[ str, int] = {"Alice": 20, "Bob": 30}
print(score)

# Union type for variables that can hold multiple types
identifier:Union[int,str] = "ID123"
identifier = 123345
print(identifier)