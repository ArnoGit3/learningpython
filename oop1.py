class dog:
    
    def __init__(self,name,breed,age):
        self.name = name
        self.breed = breed
        self.age  = age
dog1 = dog("Tito","Chihuahua",3)
print(dog1.name,dog1.breed,dog1.age)
dog2 = dog("Bob","German Shephered",2)
print(dog2.name,dog2.breed,dog2.age)