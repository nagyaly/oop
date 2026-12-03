'''
    Relations - Aggregation (has-a)
    Weak Relation
    - obj can exist alone
    - obj not deleted with the container
'''
class Professor:
    def __init__(self, title, name):
        self.title = title
        self.name = name

class Department:
    def __init__(self, name, professors=[]):
        self.name = name
        self.professors = professors
    def add_staff(self, professor):
        self.professors.append(professor)
    def show_staff(self):
        print(f"---------------- {self.name}")
        for prof in self.professors:
            print(f"{prof.title} {prof.name}")


p1 = Professor("Dr.", "Said")
p2 = Professor("Prof.", "Samir")

d1 = Department("Eng", [p1])
d2 = Department("CS", [p1, p2])

d1.show_staff()
d2.show_staff()

del d1
d2.show_staff()