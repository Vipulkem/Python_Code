f = open("demo.txt",)

#this is use for read all text 

# lines = f.readlines()
# print(lines,type(lines))


# this is use for read one line at a time

# line1 = f.readline()
# print(line1,type(line1))

# line2 = f.readline()
# print(line2,type(line2))

# line3 = f.readline()
# print(line3,type(line3))


# this is also use for read whole data
line = f.readline()
while line != "":
    print(line)
    line = f.readline()


f.close()