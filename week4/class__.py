

class Bike:
    wheels = 2 
    total_bikes = 0 #class attributes

    def __init__(self,color,speed):
        self.color = color  # instance attributes 
        self.speed = speed 
        Bike.total_bikes += 1 



    # instance method
    def drive(self):
        return f"{self.color} bike driving"

    def start(self):
        return f"{self.color} bike starting"
    
    #class method 
    @classmethod
    def get_total_bikes(cls):
        return f"total bikes :{cls.total_bikes}"

    # static method
    @staticmethod
    def im_no_ones_method():
        return f"Iam a nobody People use me i was simple here on bike class"


    
    

red_bike = Bike("Red",100)
print(red_bike.total_bikes)
blue_bike = Bike("Blue",150)
print(blue_bike.total_bikes)


print(Bike.im_no_ones_method())
print(blue_bike.im_no_ones_method())

print("Again",red_bike.total_bikes)

print(Bike.get_total_bikes())

print(red_bike.get_total_bikes())

print(red_bike.wheels)
print(blue_bike.wheels)

print(red_bike.drive())

print(blue_bike.drive())


print(red_bike.speed)
print(red_bike.color)
print(blue_bike.color)
print(blue_bike.speed)

print(type(red_bike))