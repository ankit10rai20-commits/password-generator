import random
import string

print("🔐 Password Generator")

try:
    length = int(input("Enter password length: "))
    if length < 1:
        print("Please enter a number greater than 0.")
    else:
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for i in range(length))
        print(f"Generated password: {password}")
except ValueError:
    print("❌ Invalid input! Please enter a number.")

