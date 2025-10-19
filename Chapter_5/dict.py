marks = {
    "Vijay" : 100,
    "Shubham" : 89,
    "Rakesh" : 87,
    "rohan" : 23,
    "list" : [1,2,5]
}

print(marks,type(marks))

print(marks["Vijay"])

print(marks['list'])

marks["rohan"] = 55

print(marks['rohan'])

print(marks.items())

print(marks.keys())

print(marks.values())

marks.update({"Vijay":97})

print(marks)


print(marks.get("Shivika"))   # it gives none becouse not found
# print(marks["Shivika"]) # it gives error

print(marks.get('Vijay'))

print(len(marks))