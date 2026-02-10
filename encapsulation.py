class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks #private
    def set_marks(self, marks):
        self.__marks = marks
        return marks
Student1 = Student('Annita', 70)
print(Student1.set_marks(90))
# print(Student1.marks)
# Student1.marks = 90
# print(Student1.marks)