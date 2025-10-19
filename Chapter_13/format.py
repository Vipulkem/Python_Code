def format_fun(name,age):
    return "My name is {} and my age is {}".format(name,age)

print(format_fun("Vipul",27))




def format_fun(name,age):
    return "My name is {1} and my age is {0}".format(age,name)

print(format_fun("Vipul",27))