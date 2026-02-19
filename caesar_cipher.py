def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:

        # 🔤 If character is a letter
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                result += chr((ord(char) - base - shift) % 26 + base)

        # 🔢 If character is a digit
        elif char.isdigit():
            if mode == "encrypt":
                result += str((int(char) + shift) % 10)
            else:
                result += str((int(char) - shift) % 10)

        # 🔹 Other characters remain same
        else:
            result += char

    return result


while True:
    print("\n--- Advanced Caesar Cipher Program ---")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "3":
        print("Program ended.")
        break

    if choice not in ["1", "2"]:
        print("❌ Invalid choice. Try again.")
        continue

    message = input("Enter the message: ")

    try:
        shift = int(input("Enter shift value (0–25 only): "))
    except ValueError:
        print("❌ Please enter numbers only.")
        continue

    if shift < 0 or shift > 25:
        print("❌ Shift value must be between 0 and 25.")
        continue

    if choice == "1":
        print("Encrypted message:", caesar_cipher(message, shift, "encrypt"))
    else:
        print("Decrypted message:", caesar_cipher(message, shift, "decrypt"))
