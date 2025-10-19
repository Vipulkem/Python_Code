# Walureus operator :=([ ])

#Using walrus operator
if (n := len([1,2,3,4,5])) > 3:
    print(f"List is to long ({n} elements, expexted <=3)")