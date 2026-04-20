import string
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
    
def save_password(hash_value, filename="passwords.txt"):
    with open(filename, "a") as f:
        f.write(hash_value + "\n")
def get_all_characters():
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    return lowercase, uppercase, digits, special