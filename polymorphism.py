#process of a class acquiring members of another class/a child class acquiring members of a parent class
#polymorphism -having many forms of behaviour/same method different implementation
class Dog:
    def sound(self):
        print("Woof!! Woof!!")
class Cat:
    def sound(self):
        print("Meow!! Meow!!")
d = Dog()
d.sound()
c = Cat()
c.sound()