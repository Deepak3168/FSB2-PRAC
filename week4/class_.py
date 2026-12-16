

class Car :
    wheels = 4 
    total_cars = 0
    def __init__(self,color,speed):
        self.color = color
        self.speed = speed 
        Car.total_cars+=1 


    def drive(self):
        return f"{self.color} car driving"

    def start(self):
        return f"{self.color} car starting"
    
    @classmethod
    def no_of_cars(cls):
        print(f"Total cars : {cls.total_cars}")
        return cls.total_cars

    @staticmethod
    def whoami(name):
        return f"Im a {name}"




red_car = Car("Red",100)
print(red_car.color)
print(red_car.drive())
print(red_car.wheels)

print(red_car.no_of_cars())

print(red_car.whoami("Car"))

blue_car = Car("Blue",100)

print(blue_car.wheels)
print(blue_car.drive())

print(blue_car.no_of_cars())


print(Car.whoami("Red Car"))
print(Car.total_cars)
print(Car.no_of_cars())