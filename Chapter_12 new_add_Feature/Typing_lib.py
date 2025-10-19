
from typing import List,Tuple,Dict,Union


# List of integer
number : List[int] = [1,2,3,45,654,657,4356]
print(number)

# Tuple of string and int

person : Tuple[str,int] = ("Alice",29)
print(person)

# Union type of veriable that can hold multiple type
identifire : Union[int,str] = "ID123"
print(identifire,type(identifire))


identifire = 12345
print(identifire,type(identifire))