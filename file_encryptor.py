from cryptography.fernet import Fernet

# Generate a secret key (save this to decrypt later!)
key = Fernet.generate_key()
with open('secret.key', 'wb') as key_file:
    key_file.write(key)

# Create a Fernet instance with the key
fernet = Fernet(key)

# Encrypt a file
file_name = input("Enter the name of the text file to encrypt (e.g., message.txt): ")
try:
    with open(file_name, 'rb') as file:
        file_data = file.read()
    encrypted_data = fernet.encrypt(file_data)
    with open('encrypted_' + file_name, 'wb') as encrypted_file:
        encrypted_file.write(encrypted_data)
    print(f"File encrypted! Saved as 'encrypted_{file_name}'.")
except FileNotFoundError:
    print("File not found! Make sure the file exists.")

# Decrypt the file (optional, for testing)
decrypt_choice = input("Do you want to decrypt it back? (yes/no): ")
if decrypt_choice.lower() == 'yes':
    try:
        with open('encrypted_' + file_name, 'rb') as encrypted_file:
            encrypted_data = encrypted_file.read()
        decrypted_data = fernet.decrypt(encrypted_data)
        with open('decrypted_' + file_name, 'wb') as decrypted_file:
            decrypted_file.write(decrypted_data)
        print(f"File decrypted! Saved as 'decrypted_{file_name}'.")
    except FileNotFoundError:
        print("Encrypted file not found!")