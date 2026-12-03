'''
    Relations - Association (uses-a)
    Student uses Course
    - obj uses another
    - can exist alone/independently
    - no container for each other (patient/doctor)
'''
class Course:
    def __init__(self, code, title):
        self.code = code
        self.title = title

class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []       #list of courses
    def enroll(self, course):
        self.courses.append(course)
    def show_courses(self):
        print(f"---------------- {self.name}")
        for crs in self.courses:
            print(crs.code, crs.title)
        print("----------------")


s1 = Student("Samir")
s2 = Student("Ahmed")
c1 = Course("GN111", "Intro to Comp")
c2 = Course("GN122", "Digital Logic")

s1.enroll(c1)
s1.enroll(c2)
s2.enroll(c1)

s1.show_courses()
s2.show_courses()