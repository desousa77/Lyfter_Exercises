class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Inventory:

    def __init__(self):
        self.products_list = []

    def add_product(self):
        while True:
            prod_name = input("Enter the product name: ")
            prod_price = validate_number(input("Enter the product price: $"))
            prod_quantity = validate_number(input("Enter the product quantity: "))
            
            product = Product(prod_name,prod_price, prod_quantity)
            self.products_list.append(product)
            
            while True:
                ask_continue = input("Do you want to add another product? (y/n): ").lower()
                if ask_continue == 'y':
                    break
                elif ask_continue =='n':
                    return
                else:
                    print("Please enter valid input (y/n).")
    
    def calculate_inventory_value(self):
        total_value = 0
        for product in self.products_list:
            total_value = (product.price * product.quantity) + total_value
        return total_value    

    def show_inventory(self):
        print()
        print("\n-------------- INVENTORY ---------------")
        for products in self.products_list:
            print(
                f"Product Name: {products.name} \n"
                f"Product Price: ${products.price:.2f}\n"
                f"Product Quantity: {products.quantity}\n"
            )
            print("--------------------------------------")
        print()
        print(f"The current inventory value is: ${self.calculate_inventory_value():.2f}")   


def validate_number(number):
    while True:
        try:
            value = float(number)
            if value > 0:
                return value
            number = input("Please enter a positive number: ")
        except ValueError:
            number = input("Invalid Input, Please enter a number: ")

inventory = Inventory()
inventory.add_product()
inventory.show_inventory()

