"""Unit 1 - Menu-driven number theory and pattern suite."""

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

def prime_factors(n):
    n = abs(n)
    factors, divisor = [], 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors or ([1] if n == 1 else [])

def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == abs(n)

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def numeric_pyramid(rows):
    for row in range(1, rows + 1):
        print(" " * (rows - row) + " ".join(str(x) for x in range(1, row + 1)))

def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid pattern")
        print("5. Exit")
        choice = read_int("Enter choice: ")

        if choice == 1:
            number = read_int("Enter an integer: ")
            print("Prime number." if is_prime(number) else "Not a prime number.")
            print("Prime factors:", prime_factors(number))
        elif choice == 2:
            number = read_int("Enter an integer: ")
            print("Armstrong number." if is_armstrong(number) else "Not an Armstrong number.")
            print("Palindrome." if is_palindrome(number) else "Not a palindrome.")
        elif choice == 3:
            a, b = read_int("Enter first number: "), read_int("Enter second number: ")
            common = gcd(a, b)
            lcm = abs(a * b) // common if common else 0
            print(f"GCD = {common}, LCM = {lcm}")
        elif choice == 4:
            rows = read_int("Enter number of rows (1-20): ")
            if 1 <= rows <= 20:
                numeric_pyramid(rows)
            else:
                print("Rows must be between 1 and 20.")
        elif choice == 5:
            print("Thank you!")
            break
        else:
            print("Invalid choice. Select 1 to 5.")

if __name__ == "__main__":
    main()
