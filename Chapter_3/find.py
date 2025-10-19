name = "Harry is a Good  boy  and   "

print(name.find("  "))
print(name.find("   "))
print(name.find("    ")) # return -1 if not find


name.replace("  "," ").replace("   "," ")
print(name) # string are immutabe you can not change in the string directly

name = name.replace("  "," ").replace("   "," ")
print(name)