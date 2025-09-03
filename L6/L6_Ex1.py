str = 'X-DSPAM-Confidence: 0.8475'
findAstrict=str.find(":")
findFloat=str[findAstrict+1:]
print(float(findFloat))
