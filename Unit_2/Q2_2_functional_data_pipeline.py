# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline and Recursive Toolkit

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq

def list_sum(values):
    if not values:
        return 0
    return values[0] + list_sum(values[1:])

def greet(name, message="Welcome"):
    global operations
    operations += 1
    print(message, name)

def show_details(name, course):
    global operations
    operations += 1
    print("Name:", name, "| Course:", course)

print("1. Factorial")
print("2. Fibonacci")
print("3. Recursive list sum")
print("4. Data transformation pipeline")
print("5. Function arguments and scope")

choice = input("Choose an option: ")

if choice == "1":
    number = int(input("Enter a non-negative number: "))
    if number < 0:
        print("Please enter a non-negative number.")
    else:
        print("Factorial:", factorial(number))
elif choice == "2":
    count = int(input("How many Fibonacci terms? "))
    print("Fibonacci:", fibonacci(count))
elif choice == "3":
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print("Sum:", list_sum(values))
elif choice == "4":
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))
    clean = list(filter(lambda x: x >= 0, values))
    even = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x * x, even))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    print("Without negative numbers:", clean)
    print("Even numbers:", even)
    print("Squared values:", squared)
    print("10% discounted squared values:", discounted)
elif choice == "5":
    greet("Student")
    show_details(course="B.Tech AIML", name="Abhinav")
    print("Operations performed:", operations)
else:
    print("Invalid choice.")
