# A simple calculator that performs basic arithmetic operations.

def add(x, y):
    """Adds two numbers and returns the sum."""
    return x + y

def subtract(x, y):
    """Subtracts two numbers and returns the difference."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers and returns the product."""
    return x * y

def divide(x, y):
    """Divides two numbers and returns the quotient.
    
    Handles division by zero by returning an error message.
    """
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def main():
    """Main function to run the calculator program."""
    print("Welcome to the Simple Calculator!")

    # Loop to allow for multiple calculations
    while True:
        try:
            # Get the first number from the user
            num1 = float(input("Enter the first number: "))
            
            # Get the second number from the user
            num2 = float(input("Enter the second number: "))
            
            # Display operation choices
            print("\nSelect an operation:")
            print("1. Add (+)")
            print("2. Subtract (-)")
            print("3. Multiply (*)")
            print("4. Divide (/)")
            print("5. Exit")
            
            choice = input("Enter your choice (1/2/3/4/5): ")
            
            result = None
            
            if choice == '1':
                result = add(num1, num2)
                
            elif choice == '2':
                result = subtract(num1, num2)
                
            elif choice == '3':
                result = multiply(num1, num2)
                
            elif choice == '4':
                result = divide(num1, num2)
            
            elif choice == '5':
                print("Exiting the calculator. Goodbye!")
                break
                
            else:
                print("Invalid choice. Please select a valid operation.")
                continue  # Skip to the next loop iteration
            
            # Display the result
            if result is not None:
                print(f"The result is: {result}")
        
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        
        print("\n-------------------------")

if __name__ == "__main__":
    main()