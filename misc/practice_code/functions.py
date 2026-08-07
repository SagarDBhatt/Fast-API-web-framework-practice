"""
- Create a function that takes in 3 parameters(firstname, lastname, age) and

returns a dictionary based on those values
"""

from typing import Any


def ret_names(firstname:str, lastname:str, age:int) -> dict[Any, Any]:
    namedict: dict[Any, Any] = {}
    namedict["firstname"] = firstname
    namedict["lastname"] = lastname
    namedict["age"] = age
    return namedict
    

print(ret_names(lastname="bhatt", firstname="sagar", age=25))