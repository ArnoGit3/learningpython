age = int(input("Enter Your age: "))
if age >= 18:
    print("You Qualify to be a voter")
else:
    print("You are not a qualified voter,kindly wait for the next election")
#check for the largest number among 3 numbers
a = int(input("Enter the First Number: "))
b = int(input("Enter the Second Number: "))
c = int(input("Enter the Third Number: "))
if a> b and a>c:
    print(a,"is the largest number of the three")
elif b>a and b>c:
    print(b,"is the greatest of the three ")
else:
    print(c,"is the graetest of all the three")