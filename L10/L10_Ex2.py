fname=input("Enter your file name: ")

fhand=open(fname)

messageCount=dict()

for line in fhand:
    if line.startswith("From"):
      words=line.split()
      if len(words) >=6:
        findAstrict=words[5].find(":")
        hours=words[5][:findAstrict]
        if hours not in messageCount:
           messageCount[hours]=1
        else:
             messageCount[hours]+=1

messageList=list(messageCount.items())
print(messageList)

