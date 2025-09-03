import string
enter=input("Enter your file name: ")

latter=dict()

fhand=open(enter)

for lines in fhand:
    loweCaseline=lines.lower()
    loweCaseline=loweCaseline.translate(loweCaseline.maketrans("","",string.punctuation))
    for words in loweCaseline:
        if words.isalpha():
           latter[words]= latter.get(words,0)+1



print(sorted([(v,k) for k,v in latter.items()],reverse=True))