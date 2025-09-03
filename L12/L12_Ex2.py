import socket

mysocket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
url=input("Enter your url: ")

try:
    pilcrow=url.find("//")
    slace=url.find("/",pilcrow+2)
    host=url[pilcrow+2 : slace]
    print(host)
    mysocket.connect((host,80))
    hosturl="GET"+" "+ url+ " "+"HTTP/1.0\r\n\r\n"
    print(hosturl)
    cmd=hosturl.encode()
    mysocket.send(cmd)
 
    while True:
        data=mysocket.recv(512)
        if len(data)<1:
           break
        decodeData=data.decode()
        print(decodeData[:3000])
except:
    print("Invalid url")

mysocket.close()

