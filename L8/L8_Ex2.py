file= input("Enter a file name: ")
fileContext=open(file)

for line in fileContext:
    if line.startswith("From"):
        spiltLine=line.split()
        print(spiltLine[1])