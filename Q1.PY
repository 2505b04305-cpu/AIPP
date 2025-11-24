def is_prime(n):
    # Step 1: Handle edge cases
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Step 2: Check only up to square root of n
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True
test_cases = [-10, 0, 1, 2, 3, 4, 7, 9, 11, 121, 97]
number = int(input("Enter a number to check if it's prime: "))

print(f"{number} is prime: {is_prime(number)}")


for num in test_cases:
    print(f"{num}: {is_prime(num)}")

test_cases = {
    0: False,
    1: False,
    2: True,
    3: True,
    4: False,
    9: False,
    17: True,
    25: False,
    97: True,
    100: False
}

# Validate tests
for num, expected in test_cases.items():
    result = is_prime(num)
    print(f"{num} → {result} | Expected: {expected} | {'PASS' if result == expected else 'FAIL'}")

