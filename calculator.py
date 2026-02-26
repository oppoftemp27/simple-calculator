#!/usr/bin/env python3
"""
Simple Calculator CLI App
A lightweight command-line calculator for basic arithmetic operations.
"""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract two numbers."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")


def get_operation():
    """Get a valid operation from user input."""
    valid_ops = {'+': add, '-': subtract, '*': multiply, '/': divide}
    
    while True:
        op = input("Enter operation (+, -, *, /): ").strip()
        if op in valid_ops:
            return op, valid_ops[op]
        print(f"❌ Invalid operation. Please use one of: {', '.join(valid_ops.keys())}")


def main():
    """Main calculator loop."""
    print("=" * 40)
    print("  🧮 Simple Calculator")
    print("=" * 40)
    
    while True:
        try:
            # Get user inputs
            num1 = get_number("Enter first number: ")
            op, operation = get_operation()
            num2 = get_number("Enter second number: ")
            
            # Perform calculation
            result = operation(num1, num2)
            
            # Display result
            print(f"\n✅ Result: {num1} {op} {num2} = {result}\n")
            
        except ValueError as e:
            print(f"❌ Error: {e}\n")
        except KeyboardInterrupt:
            print("\n\n👋 Thanks for using Calculator! Goodbye.")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
