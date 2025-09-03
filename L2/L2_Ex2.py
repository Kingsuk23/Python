inputHour=input("Enter your working hour: ")
inputRate=input("Enter your working rate: ")

hour=float(inputHour)
rate=float(inputRate)

payingAmount=hour*rate
print(round(payingAmount))