
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Enter a number.")

def arithmetic():
    sign = input("Enter sign (+, -, *, /): ")
    while sign not in ("+", "-", "*", "/"):
        sign = input("Invalid sign! Enter again: ")
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    if sign == "+":
        print("The Sum is", a + b)
    elif sign == "-":
        print("The Difference is", a - b)
    elif sign == "*":
        print("The Product is", a * b)
    elif sign == "/":
        while b == 0:
            b = get_number("Enter a non-zero number: ")
        print("The Quotient is", a / b)

def main():
    while True:
        print("\n1. Arithmetic\n2. Km to Miles")
        print("3. Celsius to Fahrenheit\n4. Quit")
        choice = input("Enter your choice: ")
        if choice == "1":
            arithmetic()
        elif choice == "2":
            print("Miles:", get_number("Enter km: ") * 0.621371)
        elif choice == "3":
            print("Fahrenheit:", get_number("Enter Celsius: ") * 9/5 + 32)
        elif choice == "4":
            break
        else:
            print("Invalid choice!")
        input("\nPress Enter to continue...")
main()
