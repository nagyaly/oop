class Person:
    def __init__(self, name, addr)              #constructor
        self.name = name
        self.addr = addr
##################################################
class Student:
    def __init__(self, name, addr, gpa)              #constructor
    self.name = name
    self.addr = addr
    self.gpa = gpa
##################################################

p1 = Person("Ahmed", "Alexandria")
p2 = Person("Mohamed", "Cairo")

s1 = Student("Saeed", "Cairo", 3.5)