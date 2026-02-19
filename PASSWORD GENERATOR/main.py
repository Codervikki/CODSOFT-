import random
import string

print("Password Generator")
print("1. Only Letters")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Special Characters")

choice = input("Choose complexity (1/2/3): ")
length = int(input("Enter password length: "))

if choice == "1":
    characters = string.ascii_letters
elif choice == "2":
    characters = string.ascii_letters + string.digits
elif choice == "3":
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice!")
    exit()

password = ""
for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)