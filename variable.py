calculation = True
while calculation:
    prompt = int(input("Enter the Number: "))

    if prompt %2 == 0:
        print("THIS IS AN EVEN NUMBER.")
    elif prompt == 0:
        print(prompt,"is neither odd nor even")
    else:
        print("THIS IS AN ODD NUMBER")
    prompt2 = input("Do you want to continue(Yes/No)?: ")
    if prompt2 == "No":
       calculation=False


        
    