words = ["Donkey", "ganda", "bekaar","bad"]


with open("sensor.txt", "r") as f:
    content = f.read()

for word in words:
    content = content.replace(word , "#"*len(word))

with open("sensor.txt", "w") as f:
    content = f.write(content)
