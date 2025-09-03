fname=input("Enter your file name: ")

fhand=open(fname)

messageCount=dict()

for line in fhand:
    if line.startswith("From"):
      words=line.split()
      if len(words) >=2:
        findAt=words[1].find("@")
        domainName=words[1][findAt+1:]
        if domainName not in messageCount:
           messageCount[domainName]=1
        else:
             messageCount[domainName]+=1
        
print(messageCount)