def extract_digits(n):
    if n == 0:
        return
    extract_digits(n // 10)
    print(n % 10, end=" ")

def reverse_number(n, rev=0):
    if n == 0:
        return rev
    return reverse_number(n // 10, rev * 10 + n % 10)

def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

def power_of_four(n):
    if n == 1:
        return True
    if n <= 0 or n % 4 != 0:
        return False
    return power_of_four(n // 4)

def countdown(n):
    if n == 0:
        print("Finished!")
        return
    print(n)
    countdown(n - 1)

print("1. Extracted digits:")
extract_digits(12345)

print("\n\n2. Reversed number:")
print(reverse_number(12345))

print("\n3. Reversed string:")
print(reverse_string("hello"))

print("\n4. Is power of 4?")
print(power_of_four(64))

print("\n5. Countdown:")
countdown(5)