try:
    age = int(input("Enter your age?"))
    print(20/age)
except ZeroDivisionError:
    print("You can't divide by zero")
except ValueError:
    print("Invalid Output")
finally:
    print("Goodbye")