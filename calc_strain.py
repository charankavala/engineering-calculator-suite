print("===================================")
print("  MECHANICAL ENGINEERING TOOLKIT")
print("===================================")

while True:

    print("\n1. Calculate Stress")
    print("2. Calculate Strain")
    print("3. Calculate Young's Modulus")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        force = float(input("Enter force (N): "))
        area = float(input("Enter area (m2): "))

        if area > 0:
            stress = force / area
            print("Stress =", stress, "Pa")
        else:
            print("Area must be greater than zero")

    elif choice == "2":
        original = float(input("Original length (m): "))
        change = float(input("Change in length (m): "))

        if original > 0:
            strain = change / original
            print("Strain =", strain)
        else:
            print("Length must be greater than zero")

    elif choice == "3":
        stress = float(input("Enter stress (Pa): "))
        strain = float(input("Enter strain: "))

        if strain != 0:
            youngs_modulus = stress / strain
            print("Young's Modulus =", youngs_modulus, "Pa")
        else:
            print("Strain cannot be zero")

    elif choice == "4":
        print("Thank you for using the toolkit!")
        break

    else:
        print("Invalid choice. Try again.")