class Rectangle:

    def __init__(self, width, height):
        
            
            if width < 0 or height < 0:
                raise ValueError("There is a negative value. All values must be positive")
            
            self.width = width
            self.height = height

        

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

try:
    width = float(input("Please enter the rectangle's width: "))
    height = float(input("Please enter the rectangle's height: "))

    rectangle = Rectangle(width, height)

    print("----------------------------------------------------------------------")
    print(f"The Rectangle Area is: {rectangle.get_area()}")
    print(f"The Rectangle Perimeter is: {rectangle.get_perimeter()}")
    print("----------------------------------------------------------------------")

except ValueError as error:
            print(f"Invalid Input: {error}")        