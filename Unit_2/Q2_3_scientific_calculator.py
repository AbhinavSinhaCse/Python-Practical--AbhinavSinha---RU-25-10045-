# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Show history")
    print("0. Exit")

    try:
        choice = int(input("Enter choice: "))
        if choice == 0:
            break
        if choice == 9:
            print("History:", history)
            continue

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == 1:
                answer = a + b
            elif choice == 2:
                answer = a - b
            elif choice == 3:
                answer = a * b
            elif choice == 4:
                answer = a / b
            else:
                answer = a ** b
        elif choice == 6:
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Square root of a negative number is not real.")
            answer = math.sqrt(a)
        elif choice == 7:
            a = float(input("Enter number: "))
            answer = math.log(a)
        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            answer = math.sin(math.radians(a))
        else:
            print("Invalid choice.")
            continue

        print("Result:", answer)
        history.append((choice, answer))

    except ValueError:
        print("Error: Please enter a valid number.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except OverflowError:
        print("Error: Number is too large.")
    except (NegativeSqrtError, ValueError) as error:
        print("Error:", error)
    finally:
        print("Calculation attempt completed.")

print("\nCalculator closed.")
print("Valid calculation history:", history)
