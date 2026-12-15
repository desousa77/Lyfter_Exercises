class Rectangle:

    def __init__(self, width, height):
        
        self.width = validate_value(width)
        self.height = validate_value(height)

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)    

def validate_value(number):
    while True:
        try:
            value = float(number)
            if value > 0:
                return value
            number = input("Please enter a positive number: ")
        except ValueError:
            number = input("Invalid Input, Please enter a number: ")

print("---------------------------------------------------------------------")
print()

width = validate_value(input("Please enter the rectangle's width: "))
height = validate_value(input("Please enter the rectangle's height: "))

rectangle = Rectangle(width, height)

print("----------------------------------------------------------------------")
print(f"The Rectangle Area is: {rectangle.get_area()}")
print(f"The Rectangle Perimeter is: {rectangle.get_perimeter()}")
print("----------------------------------------------------------------------")