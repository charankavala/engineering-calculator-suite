def show_menu ():
    print("\n===== MECHANICAL UNIT CONVERTER =====")
    print("1. Newton to Kilonewton")
    print("2. Kilonewton to Newton")
    print("3. Meter to Millimeter")
    print("4. Millimeter to Meter")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")


while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        value = float(input("Enter force in Newton: "))
        print("Result:", value / 1000, "kN")

    elif choice == "2":
        value = float(input("Enter force in Kilonewton: "))
        print("Result:", value * 1000, "N")

    elif choice == "3":
        value = float(input("Enter length in meters: "))
        print("Result:", value * 1000, "mm")

    elif choice == "4":
        value = float(input("Enter length in millimeters: "))
        print("Result:", value / 1000, "m")

    elif choice == "5":
        value = float(input("Enter temperature in Celsius: "))
        print("Result:", (value * 9/5) + 32, "F")

    elif choice == "6":
        value = float(input("Enter temperature in Fahrenheit: "))
        print("Result:", (value - 32) * 5/9, "C")

    elif choice == "7":
        print("Thank you for using the converter!")
        break

    else:
        print("Invalid choice. Try again.")