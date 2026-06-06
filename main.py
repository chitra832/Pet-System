from abc import ABC, abstractmethod
class Animal(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    @abstractmethod
    def make_sound(self):
        pass

class Cat(Animal):
    def make_sound(self):
        print("Meow Meow!")
        
class Dog(Animal):
    def make_sound(self):
        print("Bhow bhow!")
        
c1 = Cat("Spookie", 12)
c1.make_sound()
d1 = Dog("Henry", 18)
d1.make_sound()