class Student:
    total_students = 0

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def display(self):
        print("-" * 35)
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {Student.calculate_grade(self.marks)}")
        print("-" * 35)

    def update_marks(self, marks):
        self.marks = marks

    @classmethod
    def get_total_students(cls):
        return cls.total_students

    @staticmethod
    def calculate_grade(marks):
        if 90 <= marks <= 100:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "Fail"