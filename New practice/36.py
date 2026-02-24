# Centimeters=Inches×2.54
def inc_to_cm(inc):
    return inc * 2.54
inc = int(input("Enter the number : "))
a = inc_to_cm(inc)
print(f"{inc} in Centimeters is {a}")    