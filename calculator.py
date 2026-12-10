# Add 2 numbers
def add(num1, num2):
  return num1 + num2

# Subtract 2 numbers
def subtract(num1, num2):
  return num1 - num2

# Multiply 2 numbers
def product(num1, num2):
  return num1 * num2

# Divide 2 numbers
def divide(num1, num2):
  if num2 == 0:
    return "MATH ERROR!"
  return num1 / num2

def power(num1, exponent):
  return pow(num1, exponent)

while True:
  choice = input("Do you wish to continue? Press y for yes and n for no.\nEnter your choice: ")
  if choice == 'n':
    break

  elif choice == "y":
    number1 = int(input("Enter the first number:"))
    number2 = int(input("Enter the second number:"))  

    print("Select an operation of your choice:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")

    operation = input("Enter the operation of choice (1,2,3,4,5):")
    
    if operation not in ["1", "2", "3", "4", "5"] :    
        print ("The operation is invalid.") 
    
    else: 
        if operation == "1":
            print ("The sum of the two numbers is", add(number1, number2))
        elif operation == "2":
            print ("The difference is: ", subtract(number1, number2))
        elif operation == "3":
            print ("The product is", product(number1, number2))
        elif operation == "4":
            print("The answer of dividing the first number by the second number is", divide(number1, number2))
        elif operation == "5":
          exponent = int(input("Enter the exponent:"))
          print("The answer of number to the power of exponent is", power(number1, exponent))
else:
    print('Invalid choice! Select a valid choice') 
