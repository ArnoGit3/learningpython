#class - blueprint of an object
#object -instant of a class
class employee:
    
    #attribute/characteristics/variables
    def __init__(self,name,position,salary,gender):
        self.name = name
        self.position = position
        self.salary = salary
        self.gender = gender
        
    
    #behaviour/method
    def movement(self):
        print("Employee is Moving")
    def work(self):
        print("Employee is working")
employee1 = employee("Stella","Manager",56000,"Female")
print("Employee1 is a",employee1.gender)
employee1.movement()
employee2 = employee("Arnold","Boss",250000,"Male")
print("employee2 earns ",employee2.salary)
employee3 = employee("Maxwell","Boss",250000,"Male")
print(employee3.salary,employee3.name,employee3.gender)
