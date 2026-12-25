class Vehicle:
    def __init__(self, brand):
        self.brand = brand
        
    def move(self):
        print("Move!")
        

class Car(Vehicle):
    def move(self):
        print("Brooommm!!!")
        
c1 = Car("Toyota")
v1 = Vehicle("Royal Enfield")
c1.move()
v1.move()