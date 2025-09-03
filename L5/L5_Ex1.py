def computeGrade():
    obtainNumber=input("Enter your exam obtain number: ")

    try:
        result=float(obtainNumber)
        if result >= 0.9:
            print("A")
        elif result >= 0.8:
            print("B")
        elif result >= 0.7:
            print("C")
        elif result >= 0.6:
            print("D")
        elif result < 0.6:
            print("F")
        else:
            print("This number no recognizable")
    except:
        print("Enter only numeric number")

while True:
    computeGrade()