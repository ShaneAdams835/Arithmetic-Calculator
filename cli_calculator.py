
import calculator


def main():
    while True:
        choice = input(
            "Do you wish to continue? Press y for yes and n for no.\n"
            "Enter your choice: "
        ).lower()

        if choice == "n":
            print("Exiting calculator. Goodbye!")
            break

        elif choice == "y":
            number1 = int(input("Enter the first number: "))
            number2 = int(input("Enter the second number: "))

            print("\nSelect an operation of your choice:")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Power")

            operation = input("Enter the operation (1, 2, 3, 4, 5): ")

            if operation == "1":
                print("The sum is:", calculator.add(number1, number2))

            elif operation == "2":
                print("The difference is:", calculator.subtract(number1, number2))

            elif operation == "3":
                print("The product is:", calculator.product(number1, number2))

            elif operation == "4":
                print(
                    "The result of division is:",
                    calculator.divide(number1, number2)
                )

            elif operation == "5":
                exponent = int(input("Enter the exponent: "))
                print(
                    "The result of exponentiation is:",
                    calculator.power(number1, exponent)
                )

            else:
                print("Invalid operation. Please select a valid option.")

        else:
            print("Invalid choice! Please enter y or n.")


if __name__ == "__main__":
    main()
