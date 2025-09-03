import re
fname=open("mbox-short.txt")
number=[]
for line in fname:
    line.strip()
    nums = re.findall(r"[0-9]+", line)
    number.extend([int(n) for n in nums])

if number:
    avg =sum(number)/len(number)
    print(avg)