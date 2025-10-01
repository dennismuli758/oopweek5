# Demonstrating polymorphism with different vehicle classes.
class Car:
    def move(self):
        return "Driving 🚗 " 
class Plane:
    def move(self):
        return "Flying ✈️"
class Boat:
    def move(self):
        return "Sailing ⛵"
    
# Create instances of each class and demonstrate polymorphism.
car = Car()
plane = Plane()
boat = Boat()
print(f"Car movement: {car.move()}")
print(f"Plane movement: {plane.move()}")
print(f"Boat movement: {boat.move()}")
