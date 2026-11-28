import math
class Circle:
    
    def __init__ (self, radius):
        self.radius = radius
    
    def get_area(self):    
        area = math.pi * (self.radius ** 2)
        return area

print()
radius = float(input("Please enter the circle # 1 radius: "))
circle_1 = Circle(radius)
print()
print(f"The circle area is: {circle_1.get_area():.2f}")
print()

print()
radius = float(input("Please enter the circle # 2 radius: "))
circle_2 = Circle(radius)
print()
print(f"The circle area is: {circle_2.get_area():.2f}")
print()