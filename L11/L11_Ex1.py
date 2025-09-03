import re
regularEx=input("Enter a regular expression: ")

fname=open("mbox-short.txt")
count=0
regex=regularEx+":"
for line in fname:
    line.strip()
    if re.search(regex, line):
       count=len(line)+count

print(count)