import random
import string

print("🔐 Welcome to the Password Generator!")

# Ask user how long the password should be
length = input("Enter the desired password length: ")

if length.isdigit():
    length = int(length)
    # Define characters to use
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))

    print("Generated Password:", password)
else:
    print("Invalid input. Please enter a number.")
