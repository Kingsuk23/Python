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
messageList=list()
for k,v in messageCount.items():
   messageList.append((v,k))   

print(sorted(messageList,reverse=True)) 
print(max(messageList)[1],max(messageList)[0])
