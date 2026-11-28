LINE = "=" * 60
print(LINE)
print("Service Order System".center(60))
print(LINE)

Name = input("Name ? ")
Area = input("Area ? ")
Phone = input("Phone? ")
Hours = int(input("Hours ? "))

# Phone saaf karna - dashes aur space hatana
Phone = Phone.replace("-", "").replace(" ", "")

if len(Phone) != 11:
    print("(phone number must be 11 digits)")
else:
    print(LINE)
    print("1. AC Service 1000, Additional Hours 800")
    print("2. Carpenter 1200, Additional Hours 800")
    print("3. Electrician 1500, Additional Hours 900")
    print(LINE)

    choice = int(input("Select Service (1/2/3): "))

    if choice == 1:
        base = 1000
        extra = 800
    elif choice == 2:
        base = 1200
        extra = 800
    elif choice == 3:
        base = 1500
        extra = 900

    # Pehla hour base me, baaki extra
    if Hours > 1:
        total = base + (Hours - 1) * extra
    else:
        total = base

    print(LINE)
    print(f"Thankyou for Order {Name}")
    print(f"Our Representative will arrive to {Area}")
    print(f"your contact no is {Phone}")
    print(f"Your total Bill payable is : {total}")
    print(LINE)