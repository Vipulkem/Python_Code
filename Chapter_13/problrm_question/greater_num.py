from functools import reduce
a = [5436,35,6375,45545,654265,5686,7563,746,745,5673,0,568,765,5876,6543]


def greater(a,b):
    if a>b:
        return a
    return b

print(reduce(greater,a)) 