Buying = True
goods = []
while Buying:
    item = input("Enter The item Bought: ")
    price = float(input("Enter The price of item bought: "))
    goods.append({"item":item,"price":price})
    quiz = input("Are u still Buying?(Yes/No) : ")
    if quiz == "No":
        Buying = False
        name = input("Enter Your name: ")
print("\n\t----Thanks",name,"for shopping with us-----")
print("\n\t---Items Bought---")
for good in goods:
    print(f"{good['item']:<15} ............ {good['price']:.1f}")
print("----------------------------------------------")
