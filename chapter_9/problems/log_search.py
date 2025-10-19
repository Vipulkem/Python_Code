with open("log.txt") as f:
    content = f.read()

if "pthon" in content:
    print("python is present in the file")
else:
    print("python is not present in the log file")