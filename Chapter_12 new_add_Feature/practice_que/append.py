n = int(input("Enter the number : "))

table = [n*i for i in range(1,11)]
print(table)

with open("table.txt","a") as t:
    t.write(f"Table of : {n} \n {str(table)}  \n")