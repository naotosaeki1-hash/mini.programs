import secrets
import string

def get_length():
    while True:
        try:
            length = int(input("Please enter a length: "))
            if length > 0:
                return length
        except ValueError:
            print("Please enter a number")

def get_character_set():
    uppercase = input("Use uppercase letters? y/n ").lower()=="y"
    numbers = input("Use numbers? y/n ").lower()=="y"
    symbols = input("Use symbols? y/n ").lower()=="y"
    if not uppercase and not numbers and not symbols:
        print('Only lowercase letters')
    return uppercase,numbers,symbols


def generate_password(length,uppercase,numbers,symbols):
    password = ""
    characters = string.ascii_lowercase
    if uppercase:
        characters += string.ascii_uppercase
    if numbers:
        characters += string.digits
    if symbols:
        characters += string.punctuation
    for _ in range(length):
        password += secrets.choice(characters)
    return password


def main():
    length = get_length()
    uppercase, numbers, symbols = get_character_set()
    password1 = generate_password(length,uppercase,numbers,symbols)
    print(password1)

main()