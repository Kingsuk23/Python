while True:
    value=input("Enter Value: ")
    try:
        if value=="done":
            break;
        finalValue=int(value)
        print(finalValue)
    except:
        print("Invalid input")
        continue
