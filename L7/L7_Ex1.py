file=input("Enter your file name: ")
fileContext=open(file)

for line in fileContext:
    print(line.upper())