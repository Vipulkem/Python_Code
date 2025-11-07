import json

data = {
    'name' : "Bhawna",
    "Age" :18,
    "subject" :["Bio","Physics","Chemistry"],
    'is_Active' : True
}


# Writhing data in json file
file =  open("demo.json", 'w')  # open file in writing mode
json.dump(data,file,indent=4)
file.close()
print("Data written in json file")


file = open("Demo.json",'r')
data = json.load(file)
print("data of the file : ",data)
file.close()