APP_NAME = "BILL CALCULATOR"
LINE = "=" * 100
print(LINE)
print(APP_NAME.center(100))
print(LINE)

Unit = int(input("please enter units: "))
price = 40
bill = Unit * price

if Unit > 500:
    print("Additional fixed charges 1000")
    bill = bill + 1000

print("total bill is", bill)
print(LINE)