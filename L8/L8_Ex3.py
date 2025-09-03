
numberList=list()

while True:
    inputValue=input("Enter your number: ")
    if inputValue=="done":
        print("big number is", max(numberList))
        print("small number is", min(numberList))
        break
    try:
        value=int(inputValue);
        numberList.append(value)
    except:
        print("Invalid input")
        continue

