def computePay():
    inputHour=input("Enter your working hour: ")
    inputRate=input("Enter your working rate: ")

    try:
        hour=int(inputHour)
        rate=int(inputRate)
    except:
        print("Error, please enter numeric input")

    payingAmount=hour*rate

    if(hour>40):
        otp=(hour-40)*(rate*1.5)
        print(payingAmount+otp)
    else:
        print(payingAmount)

computePay()


