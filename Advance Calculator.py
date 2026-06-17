def add(*args):
    return sum(args)

def subtract(*args):
    result = args[0]
    for num in args[1:]:
        result -= num
    return result

def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result

def divide(*args):
    result = args[0]
    for num in args[1:]:
        if num == 0:
            return "Error: Division by zero"
        result /= num
    return result

while True:
    print("\nSelect operation:")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == '5':
        print("Goodbye!")
        break

    nums = input("Enter numbers separated by space: ")
    try:
        args = [float(n) for n in nums.split()]
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        continue

    if len(args) < 2:
        print("Please enter at least two numbers.")
        continue

    if choice == '1':
        print("Result:", add(*args))
    elif choice == '2':
        print("Result:", subtract(*args))
    elif choice == '3':
        print("Result:", multiply(*args))
    elif choice == '4':
        print("Result:", divide(*args))
    else:
        print("Invalid choice. Please select from 1 to 5.")