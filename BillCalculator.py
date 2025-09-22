def calculateBill(name,*args):
    total = 0
    for i in args:
        total += i
    print("Username:" ,name)
    print("Total Amount:" ,total)

calculateBill("Bhagee",100,23,45,67)
calculateBill("Sree",87,24)

