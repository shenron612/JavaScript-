from unittest import result


def hello_world():
    print("Hello World")
hello_world()
def salutation(Name):
    print(f"Good Morning {Name}")
salutation('Elisha')
salutation('Judith')
def intro(lastname,age):
    print(f"My name is {lastname} and I am {age} yrs old")
intro('Wanyama',18)
intro('Joy',17)
# a = int(input("Enter first number"))
# b = int(input("Enter second number"))
# def add_numbers(a, b):
#     print("The sum is:", a+b)
# add_numbers(a,b)
def summation(number1, number2):
    total = number1 + number2
    print(total)
summation(number1=34,number2=5)
summation(number1=3,number2=56)
def multiply(number1, number2):
    result = number1 * number2
    return result
print(multiply(number1=34,number2=25))
def check_number(number1):
    if number1 < 0:
        return "The number is negative"
    elif number1 > 0:
        return "The number is positive"
    else:
        return "The number is zero"
print(check_number(7))
def calculate_bmi(height, weight):
    return weight / (height ** 2)

def bmi_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

height = float(input("Please enter your height in meters: "))
weight = float(input("Please enter your weight in kg: "))

bmi = calculate_bmi(height, weight)

print("Your BMI is:", round(bmi, 2))
print("Status:", bmi_status(bmi))

