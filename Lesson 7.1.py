print("ELECTRICITY BILL CALCULATOR")

print("R - Residential")
print("C - Commercial")
print("I - Industrial")

type = input("Enter type of electricity(R/C/I): ")
units = float(input("Enter electricity consumption in kWh: "))

if type == "R" or type == "r":
    if units <= 500:
        bill = units * 0.20
    else:
        bill = (500 * 0.20) + ((units - 500) * 0.30)

elif type == "C" or type == "c":
    if units <= 500:
        bill = units * 0.20
    else:
        bill = (500 * 0.20) + ((units - 500) * 0.30)

elif type == "I" or type == "i":
    if units <= 500:
        bill = units * 0.20
    else:
        bill = (500 * 0.20) + ((units - 500) * 0.30)

else:
    print("Invalid Electricity type")
    exit()

print("Electricity Bill")
print("Electricity Type:", type)
print("Units Consumed:", units, "kWh")
print("Total Bill: ", round(bill, 2))