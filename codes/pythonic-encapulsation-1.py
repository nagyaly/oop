class Student:
    def __init__(self, name):
        self.name = name

    @property
    def gpa(self):
        return self.__gpa
    @gpa.setter
    def gpa(self, value):
        if value < 0 or value > 4:
            print("GPA must be between 0 and 4")
        else:
            self.__gpa = value
            
    def __str__(self):
        return f"{self.name}, gpa: {self.gpa}"

s1 = Student("Ahmed")
s1.gpa = 3.5
print(s1)
s1.gpa = 5.5
print(s1)
