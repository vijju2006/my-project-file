class Student:
    def __init__(self, sid, name, m1, m2, m3):
        self.sid = sid
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total(self):
        return self.m1 + self.m2 + self.m3

    def average(self):
        return self.total() / 3

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def result(self):
        if self.m1 >= 35 and self.m2 >= 35 and self.m3 >= 35:
            return "Pass"
        return "Fail"

    def display(self):
        print("\n----- Student Report -----")
        print("ID:", self.sid)
        print("Name:", self.name)
        print("Marks:", self.m1, self.m2, self.m3)
        print("Total:", self.total())
        print("Average:", round(self.average(), 2))
        print("Grade:", self.grade())
        print("Result:", self.result())


class GradeManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        sid = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        m1 = int(input("Enter Marks1: "))
        m2 = int(input("Enter Marks2: "))
        m3 = int(input("Enter Marks3: "))
        self.students.append(Student(sid, name, m1, m2, m3))
        print("Student Added Successfully!")

    def search_student(self):
        sid = input("Enter Student ID: ")
        for student in self.students:
            if student.sid == sid:
                student.display()
                return
        print("Student Not Found!")

    def display_all(self):
        if len(self.students) == 0:
            print("No Student Records Found!")
            return
        for student in self.students:
            student.display()


gm = GradeManagement()

while True:
    print("\n===== STUDENT GRADE MANAGEMENT =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        gm.add_student()
    elif choice == 2:
        gm.search_student()
    elif choice == 3:
        gm.display_all()
    elif choice == 4:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")