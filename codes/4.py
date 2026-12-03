class Person:
    def __init__(self, name, addr):
        self.name = name
        self.addr = addr
    def display(self):
        print(f"{self.name}\t\t{self.addr}")
###########################################
class User:
    def __init__(self, email, password):
        self.email = email
        self.password = password
    def display(self):
        print(f"{self.email}\t\t{self.password}")
###########################################
class Student(User, Person):
    def __init__(self, name, addr, email, password, gpa):
        # super().__init__(name, addr)
        # super().__init__(email, password)
        Person.__init__(self, name, addr)
        User.__init__(self, email, password)
        self.gpa = gpa
    def display(self):
        Person.display(self)
        User.display(self)
        # super().display()     #will follow MRO
        print(f"GPA: {self.gpa}")
###########################################x

s1 = Student("Ahmed", "Alex", "ahmed@aast.edu", "test@123", 3.5)
s1.display()

print(Person.mro())
print(User.mro())
print(Student.mro())


# print(Person.__mro__)
# print(User.__mro__)
# print(Student.__mro__)