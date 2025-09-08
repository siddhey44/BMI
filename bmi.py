name = input("Enter your name :-")
gen = input("Enter your Gender Male / Female :-")
hight = int(input("Enter your Hight in Centimeter(cm) :-"))
wight = float(input("Enter your wight in Kilogram(Kg)"))

m = hight/100
m2 = m**2
m3 = round(m2,2)
bmi = wight/m3
bmi2 = round(bmi,2)
print(f"{name} , Your BMI index is {bmi2}")

if bmi2 <= 18.5 :
    print(f"{name} < Your are uderwight ")

elif (bmi2 >= 18.5)  &  (bmi2 <= 25.00) :
    print(f"{name} your are Normal BMI ")

elif (bmi2 >= 25.1) & (bmi2 <= 30.00) :
    print(f"{name} your are Overwight BMI ")

elif (bmi2 >= 30.1) & (bmi2 <= 45.00):
    print(f"{name} your are Obesity BMI")