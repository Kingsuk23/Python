import urllib.request,urllib.parse,urllib.error

url=input("Enter your url: ")

try:
    print(url)
    fhand=urllib.request.urlopen(url)
    for line in fhand:
        print(line.decode()[:3000])
except:
    print("Invalid url")



