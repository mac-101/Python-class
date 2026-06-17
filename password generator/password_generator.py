import random
import string

num_passwords = int(input("Enter the number of passwords to generate: "))
password_length = int(input("Enter the number of characters for each password: "))

characters = string.ascii_letters + string.digits + string.punctuation

print("\nGenerated Passwords:")
for i in range(num_passwords):
    password = ''.join(random.choice(characters) for _ in range(password_length))
    print(f"Password {i + 1}: {password}")