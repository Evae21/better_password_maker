import random
import string

def generate_password(length=16, use_digits=True, use_symbols=True):
    chars = string.ascii_letters
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    password = ''.join(random.choice(chars) for _ in range(length))
    return password


def main():
    print("Генератор паролів v1.0")
    print("-" * 35)
    
    try:
        length = int(input("Довжина пароля (8-32) → ") or 16)
        length = max(8, min(32, length))
        
        digits = input("Додавати цифри? (y/n) → ").lower() != 'n'
        symbols = input("Додавати символи? (y/n) → ").lower() != 'n'
        
        pw = generate_password(length, digits, symbols)
        print("\nВаш новий пароль:")
        print("  " + pw)
        print("\nЗбережіть його в безпечному місці!")
        
    except ValueError:
        print("Введіть коректне число для довжини.")


if __name__ == "__main__":
    main()
