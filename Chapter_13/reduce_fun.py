l = [1,2,3,4,5,6,7,8,9,80,90,99]
from functools import reduce
def sum(a,b):
    return a+b

print(reduce(sum,l))

def mul(a,b):
    return a*b

print(reduce(mul,l))