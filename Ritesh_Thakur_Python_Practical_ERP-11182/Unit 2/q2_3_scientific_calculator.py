"""Unit 2 - Scientific calculator with exception handling."""
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative real number is requested."""

def calculate(choice, value, second=None):
    if choice == "1": return value + second
    if choice == "2": return value - second
    if choice == "3": return value * second
    if choice == "4":
        if second == 0: raise ZeroDivisionError("Cannot divide by zero.")
        return value / second
    if choice == "5": return value ** second
    if choice == "6":
        if value < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if choice == "7":
        if value <= 0: raise ValueError("Logarithm input must be greater than zero.")
        return math.log10(value)
    if choice == "8": return math.sin(math.radians(value))
    raise ValueError("Invalid operation.")

def main():
    history = []
    while True:
        print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
        print("6.Square root 7.Log base 10 8.Sine (degrees) 9.History 0.Exit")
        choice = input("Choose operation: ").strip()
        if choice == "0":
            print("Calculator closed.")
            break
        if choice == "9":
            print("\n".join(history) if history else "No calculations yet.")
            continue
        try:
            a = float(input("Enter number: "))
            b = float(input("Enter second number: ")) if choice in {"1","2","3","4","5"} else None
            result = calculate(choice, a, b)
            record = f"Operation {choice}: result = {result:.6g}"
            print(record)
            history.append(record)
        except (ValueError, ZeroDivisionError, NegativeSqrtError, OverflowError) as error:
            print("Error:", error)
        finally:
            print("Calculation attempt completed.")

if __name__ == "__main__":
    main()
