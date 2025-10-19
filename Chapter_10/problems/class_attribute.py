class Demo:
    a=4

o = Demo()
print(o.a)  #

o.a = 9  # instance attribute is set

print(o.a)
print(Demo.a) # print the class attribute