def add ():
    while True:
        try:
            num1= float(input("enter an addends: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue

    while True:
        try:
            num2= float(input("enter the second addends: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue
    return num1 + num2

def sub ():
    while True:
        try:
            num1= float(input("enter minuend: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue

    while True:
        try:
            num2= float(input("enter the subtrahend: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue
        
    return num1 - num2

def mul ():
    while True:
        try:
            num1= float(input("enter a factor: "))
            break
        

        except ValueError:
            print("invalid input, please try again.")
            continue

    while True:
        try:
            num2= float(input("enter the second factor: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue
    return num1 * num2

def div ():
    while True:
        try:
            num1= float(input("enter the dividend: "))
            break

        except ValueError:
            print("invalid input, please try again.")
            continue


    while True:
        try:
            num2= float(input("enter the divisor: "))

            if num2 == 0:
                print("Cannot divide by 0!")
                print("Please try again!")
                continue

            break

        except ValueError :
            print("invalid input! ")
            print("please eneter a number")
            continue
    
    return num1 / num2




print("~~ calculator ~~")
print("1. addition")
print("2. subtraction")
print("3. multiplication")
print("4. division")
print("5. exit")

while True:
    choices = [1,2,3,4,5]
    try:
        choice = int(input("Enter the operation of your choice: [1,2,3,4,5]: "))

    except ValueError:
        print("invalid input, please try again")
        continue
    

    if choice in choices:
        if choice == 1:
            result= add()
            print(f"Answer : {result:.2f}")
            
        elif choice == 2:
            result=sub()
            print(f"Answer : {result:.2f}")
            
        elif choice == 3:
            result=  mul()
            print(f"Answer : {result:.2f}")
            
        elif choice == 4:
            result= div()
            print(f"Answer : {result:.2f}")
            
        else:
            print("thanks for using calculator!")
            break
    else:
        print("invalid choice, please try again.")

