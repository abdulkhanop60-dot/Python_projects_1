def C_to_F(C):
    return (C*9/5)+32

C = float(input("Enter The Tempreture : "))
a = C_to_F(C)
print(f"Tempreture {C} in Fahrenhiet is {round(a , 2)}")