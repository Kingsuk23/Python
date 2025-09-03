fname=input("Enter your file name: ")

fhand=open(fname)

messageCount=dict()

for line in fhand:
    if line.startswith("From"):
      words=line.split()
      if len(words) >=2:
        if words[1] not in messageCount:
           messageCount[words[1]]=1
        else:
             messageCount[words[1]]+=1
        
print(max(messageCount),messageCount[max(messageCount)])
print(min(messageCount),messageCount[min(messageCount)])