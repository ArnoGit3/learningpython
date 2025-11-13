#Exception/error
try:
    name  = "Arnold"
    print(name)
except:
    print("Something Went Wrong.")
finally:
    print("Success!")
#break
while True:
    name = input("Enter Your Name: ")
    city = input("Which City would you like to Visit?: ")
    prompt2 = input("Would You like to Continue ?(Yes/No)")
    if prompt2 == "No":
        break
    print(name,"Would like to visit",city)
    
#continue
a = 0
while a < 100:
    a+=1
    if a %2 == 0:
        continue
    print("Number : ",a)
