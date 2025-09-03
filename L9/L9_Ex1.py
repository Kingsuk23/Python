fname=input("Enter your file name: ")

fhand=open(fname)

messageCount=dict()

for line in fhand:
    if line.startswith("From"):
      words=line.split()
      if len(words) >=3:
        if words[2] not in messageCount:
           messageCount[words[2]]=1
        else:
             messageCount[words[2]]+=1
        
print(messageCount)