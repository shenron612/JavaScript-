age = 2
if age >= 4:
    print("You are legible to start schooling")
else:
    print("You are not legible to start schooling")
temperature = int(input("Enter the current temperature in degrees Celsius: "))
if int(temperature) > 30:
    print("It's a hot day")
else:
    print("It's a cold day")
Age = int(input("Enter your age in years: "))
if Age >= 18:
    print("Eligible to vote")
else:
    print("You are not eligible to vote")
score = -23
if score >= 80 and score <= 100:
    print("You have grade A")
elif score >= 65 and score <= 80:
    print("You have grade B")
elif score >= 50 and score <= 65:
    print("You have grade C")
elif score >= 30 and score <= 50:
    print("You have grade D")
elif score >= 0 and score <= 30:
    print("You have grade E")
else:
    print("Please enter a number between 0 and 100")
Weight = float(input("Enter your weight in kg: "))
Height = float(input("Enter your height in m: "))
BMI = Weight / (Height**2)
if BMI < 18.5:
    print("Underweight")
if BMI >= 18.5 and BMI <= 24.9:
    print("Normal weight")
if BMI >= 25 and BMI <= 29.9:
    print("Overweight")
if BMI >= 30:
    print("Obese")