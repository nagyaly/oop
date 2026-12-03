'''
    Relations - Composition (part-of)
    Strong Relation
    - the part cannot exist alone
    - the part is deleted with the [owner]
'''
class Engine:
    def __init__(self, power):
        self.power = power
    def start(self):
        print(f"Engine: {self.power} started 🚀")
    def __del__(self):
        print(f"Engine: {self.power} deleted ❌")

class Car:
    def __init__(self, model, power):
        self.model = model
        self.engine = Engine(power)
    def drive(self):
        self.engine.start()
        print(f"Car: {self.model} is moving 🚗")
    def __del__(self):
        print(f"Car: {self.model} deleted ❌")

c1 = Car("BMW", 1500)
c1.drive()
del c1