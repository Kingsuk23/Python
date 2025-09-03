files=input("Enter your file name: ")
fileContext=open(files)
textList=list()

for line in fileContext:
    for word in line.split():
       textList.append(word.strip())

textList.sort()
print(textList)