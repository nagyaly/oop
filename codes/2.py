class Person:
    def __init__(self, name, addr):              #constructor
        self.name = name
        self.addr = addr
    def display(self):
        print(f"{self.name}\t\t{self.addr}")
##################################################
class Student(Person):
    def __init__(self, name, addr, gpa):              #constructor
        super().__init__(name, addr)                     #call super class constructor
        self.gpa = gpa
    def display(self):                                #Override the parent display
        print(f"{self.name}\t\t{self.addr}\t\tgpa: {self.gpa}")
##################################################
class PostGraduateStudent(Student):
    def __init__(self, name, addr, gpa, thesis):              #constructor
        super().__init__(name, addr, gpa)
        self.thesis = thesis
    def display(self):                                #Override the display of (Student)
        print(f"{self.name}\t\t{self.addr}\t\tgpa: {self.gpa}\t\t thesis: {self.thesis}")
##################################################
class UnderGraduateStudent(Student):
    def __init__(self, name, addr, gpa, major):              #constructor
        super().__init__(name, addr, gpa)
        self.major = major
    def display(self):                                #Override the display of (Student)
        print(f"{self.name}\t\t{self.addr}\t\tgpa: {self.gpa}\t\t major: {self.major}")
##################################################

p1 = Person("Ahmed", "Alexandria")
p1.display()

p2 = Person("Mohamed", "Cairo")
p2.display()

s1 = Student("Saeed", "Cairo", 3.5)
s1.display()

s2 = PostGraduateStudent("Karim", "Matrouh", 2.9, "LLms")
s2.display()

s3 = UnderGraduateStudent("Mariam", "Siwess", 3.6, "Data Science")
s3.display()


# print(isinstance(p1, Person))
# print(isinstance(p1, Student))

# print(isinstance(s1, Student))
# print(isinstance(s1, Person))

print(issubclass(UnderGraduateStudent, Student))
print(issubclass(UnderGraduateStudent, Person))
print(issubclass(Student, UnderGraduateStudent))