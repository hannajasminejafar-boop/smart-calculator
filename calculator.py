import math

history = []
memory = 0


def show_menu():
    print("\n=== Smart Calculator ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. Show History")
    print("8. Memory Store (save last result)")
    print("9. Memory Recall")
    print("0. Exit")


def get_numbers(count=2):
    try:
        if count == 1:
            return float(input("Enter number: "))
        else:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            return a, b
    except ValueError:
        print("Invalid input.")
        return None


def calculator():
    global memory
    last_result = None

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == '0':
            print("Goodbye.")
            break

        if choice in ['1', '2', '3', '4', '5']:
            nums = get_numbers()
            if not nums:
                continue
            a, b = nums

            if choice == '1':
                result = a + b
                op = "+"
            elif choice == '2':
                result = a - b
                op = "-"
            elif choice == '3':
                result = a * b
                op = "*"
            elif choice == '4':
                if b == 0:
                    print("Cannot divide by zero.")
                    continue
                result = a / b
                op = "/"
            elif choice == '5':
                result = a ** b
                op = "^"

            print("Result:", result)
            history.append(f"{a} {op} {b} = {result}")
            last_result = result

        elif choice == '6':
            num = get_numbers(1)
            if num is None:
                continue
            if num < 0:
                print("Cannot take square root of negative number.")
                continue
            result = math.sqrt(num)
            print("Result:", result)
            history.append(f"√{num} = {result}")
            last_result = result

        elif choice == '7':
            print("\n--- History ---")
            if not history:
                print("No calculations yet.")
            else:
                for item in history:
                    print(item)

        elif choice == '8':
            if last_result is None:
                print("No result to store.")
            else:
                memory = last_result
                print("Stored in memory.")

        elif choice == '9':
            print("Memory value:", memory)

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    calculator()