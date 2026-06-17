def addition(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    if y == 0:
        return "Error division with zero"
    return x/y
while True:
    print("\nSelect operation:")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == "5":
     print("Goodbye")
     break
    
    num_1 = float(input("Input first number:"))
    num_2 = float(input("Enter second numder:"))

    if choice == '1':
        print("Result:", addition(num_1, num_2))
    elif choice == '2':
        print("Result:", subtract(num_1, num_2))
    elif choice == '3':
        print("Result:", multiplication(num_1, num_2))
    elif choice == '4':
        print("Result:", division(num_1, num_2))
    else:
        print("Invalid input")


