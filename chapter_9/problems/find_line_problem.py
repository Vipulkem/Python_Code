line_no = 1
with open("log.txt") as f:
    lines = f.readlines()
for line in lines:
    if "python" in line:
        print(f"python is present in the file. Line No {line_no}")
        break
    line_no += 1
else:
    print("python is not present in the log file")