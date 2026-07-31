# ---------------------------------------------------------
# Question 7
# Create a list of prime numbers using
# list comprehension and a helper function
# ---------------------------------------------------------

def is_prime(number):

    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


numbers = list(map(int, input("Enter numbers: ").split()))

prime_numbers = [num for num in numbers if is_prime(num)]

print("Prime Numbers:")
print(prime_numbers)