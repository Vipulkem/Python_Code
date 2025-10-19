import os

# select the directory whose content you list
directory_path = '/'

# Use the os module to list the directory content
contents = os.listdir(directory_path)
print(contents)