class Car:
    wheel_number = 4
    gas_type = "diesel"

    def my_first_method(self):
        print("Hello OOP World!")

    def show_history(self, miles, crashes):
        print(f"This car has {miles} miles, {crashes} crashes and {self.wheel_number} wheels.")

    def upgrade_engine(self):
        if self.gas_type == 'diesel':
            print("Replacing the diesel engine with a super gasoline engine for $2,000.")
            self.gas_type = 'super'
        else:
            print("This car already has a super gasoline engine!")    

my_car = Car()

my_truck = Car()
my_truck.wheel_number = 6

my_bigger_truck = Car()
my_bigger_truck.wheel_number = 8

my_car.show_history(45000, 2) 
my_truck.show_history(25000, 1)
my_bigger_truck.show_history(15000, 0)       
print()
print("First car")
my_car_1 = Car()
print("Car manufacture")
print(my_car_1.gas_type)
print()
my_car_1.upgrade_engine()
print("Upgraded Car.!!")
print(my_car_1.gas_type)
print()

print("Second Car.")
my_car_2 = Car()
print(my_car_2.gas_type)
