print("MECHANICAL ENGINEERING CALCULATOR")
print("----------------------------------")

force = float(input("Enter force in Newtons: "))
area = float(input("Enter area in square metres: "))

stress = force / area

print("Applied Force:", force, "N")
print("Area:", area, "m^2")
print("Calculated Stress:", stress, "Pa")