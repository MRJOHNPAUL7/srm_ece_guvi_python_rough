units = int(input("Enter the number of units consumed: "))
bill = 0

if (units <= 100):
    bill = units * 5
elif (units <= 200):
    bill = (units) * 7
else:
    bill = (units ) * 10
print("Total electricity bill is: ₹", bill)
