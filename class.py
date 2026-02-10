class Student:
    def __init__(self, name,gender, age, fee_paid):
        self.name = name
        self.gender = gender
        self.age = age
        self.fee_paid = fee_paid
    def fee_balance(self):
        return 50000 - self.fee_paid
    def paid_rate(self,total_amount):
        return (self.fee_paid/total_amount)*100
Student1 = Student('John', 'Male', 19, 20000)
print(Student1.fee_balance())
print(Student1.paid_rate(50000))
Student2 = Student('Esther', 'Female', 21, 10000)
print(Student2.fee_balance())
Student3 = Student('Anna', 'Female', 22, 5000)
print(Student3.fee_balance())
print(Student1.name)
print(Student3.gender)