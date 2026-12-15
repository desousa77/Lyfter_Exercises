class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "The animal makes a sound"
        
class Dog(Animal):

    def speak(self):
        return "Guau Guau..!!"

class Cat(Animal):
    
    def speak(self):
        return "Miau Miau..!!"

dog = Dog("Max.!!")
cat = Cat("Kitty.!!")
print()
print(f"{dog.name}: {dog.speak()}")
print(f"{cat.name}: {cat.speak()}")