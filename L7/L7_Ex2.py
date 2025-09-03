file=input("Enter your file name: ")
fileContext=open(file)
totalNumber=0
count=0
for line in fileContext:
    if line.startswith("X-DSPAM-Confidence:"):
        count=count+1
        astrictIndex=line.find(":")
        number=float(line[astrictIndex+1:])
        totalNumber=totalNumber+number

print("total average",totalNumber/count)