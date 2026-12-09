BLUE = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Bus:
    def __init__(self, max_passengers):
        self.max_passengers = max_passengers
        self.passengers = []

    def is_bus_full(self):
        return len(self.passengers) >= self.max_passengers
        
    def add_passenger(self, person):
        if not self.is_bus_full():    
            self.passengers.append(person)
            print()
            print(f"{YELLOW}{person.name}, {GREEN}has boarded the bus")
            return True
        else:
            print()
            print(f"{RED}Sorry, the bus is full. Please wait for the next one.")
            return False
    
    def show_passengers(self):
        print()
        print(f"{YELLOW}Bus Passengers Report.")
        print()
        if not self.passengers:
            print(f"{RED}There are no passengers on this bus")
        else:    
            for index, passenger in enumerate(self.passengers, start=1):
                print(f"{GREEN}Passenger # {YELLOW}{index}. {passenger.name} {GREEN}| Age: {YELLOW}{passenger.age}")

    def get_passenger_to_drop_off(self):
        print()
        name = input(f"{GREEN}Enter the passenger name: {BLUE}").lower()
        return name
    
    def remove_passenger(self, name):
        for passenger in self.passengers:
            if name == passenger.name:
                self.passengers.remove(passenger)
                print(f"{RED}The passenger {YELLOW}{passenger.name}{RED}, has gotten off the bus.")
                return True
            
        print(f"{YELLOW}The passenger: {GREEN}{name}, {YELLOW}is not in this bus.")
        return False

def get_person_to_the_bus():
    print()
    name = input(f"{GREEN}Please enter the person full NAME: {YELLOW}").lower()
    while True:
        age = input(f"{GREEN}Please enter the person AGE: {YELLOW}")
        if age.isdigit():
            age = int(age)
            person = Person(name=name, age=age)
            return person
        else:
            print(f"{RED}Please enter numbers only for the AGE.")


def get_max_passengers():
    while True:
        try:
            print()
            max_passengers = int(input(f"{BLUE}Enter the maximum number of passengers for the bus: {GREEN}"))

            if max_passengers >0:
                print()
                print(f"{YELLOW}The maximum number of passengers is: {GREEN}{max_passengers}")
                return max_passengers
            else:
                print(f"{RED}The bus capacity must be greater than zero.")
        except ValueError:
            print(f"{RED}Please enter a valid integer.!!!")

def get_yes_no_answer(message):
    while True:
        answer = input(message).lower().strip()

        if answer in ('y', 'n'):
            return answer
        else:
            print(f"Invalid input. Please enter (y/n).")

def main():
    max_capacity = get_max_passengers()
    bus = Bus(max_capacity)
    
    while True:

        if not bus.is_bus_full():
            person = get_person_to_the_bus()
            passenger_added = bus.add_passenger(person)

            if passenger_added:
                print()
                answer = get_yes_no_answer(f"Do you want to add other passenger? (y/n): {YELLOW}")
            
                if answer == 'n':
                    bus.show_passengers()
                    break    
        else:
            print()
            print(f"{RED}Sorry, the bus is full. Please wait for the next one.") 
            bus.show_passengers()

            drop_off = get_yes_no_answer(f"{YELLOW}Would you like to drop off a passenger? (y/n): {GREEN}")
            
            if drop_off == 'y':
                name_passenger = bus.get_passenger_to_drop_off()
                passenger_removed = bus.remove_passenger(name_passenger)

                if passenger_removed:
                    bus.show_passengers()
                    print()
                    print(f"{YELLOW}Try to board another passenger.")    
                else:                   
                    continue
                
            elif drop_off =='n':
                break
    print()
    print(f"{YELLOW}-----------------------------------------------------------")
    print(f"{GREEN}Thank you for using the Programming Bus.!")        

if __name__ =='__main__':
    main()