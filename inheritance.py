#inheritance - a class acquire the members of another class
class Animal:#parent class/super class/base class - the giver of contents
    isMammal = True
    
    def movement(self):
        print("Animal is moving")

class Duck(Animal):#child class/subclass/derived class - borrowing contents
    hasFeathers =  True
    
    def swim(self):
        print("Duck is Swimming")
    def sound(self):
        print("Quack!!!!!")
class Cat:
    def meow(self):
        print("Meow!! Meow!! Meow!!")
#creating objects
a = Animal()
d = Duck()
d.movement()
c = Cat()
    
