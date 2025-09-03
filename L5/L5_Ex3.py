maxNumber=None
minNumber=None

while True:
    number=input("Enter your number: ");
    if number =="done":
        break
    try:
    
        finalValue=int(number)
  
        
        if maxNumber is None or finalValue > maxNumber:
            maxNumber=finalValue
        if minNumber is None or finalValue< maxNumber:
            minNumber=finalValue
       
    except:
        print("Invalid Input")
        continue
print("Max number: ", maxNumber)
print("Min number: ",minNumber)