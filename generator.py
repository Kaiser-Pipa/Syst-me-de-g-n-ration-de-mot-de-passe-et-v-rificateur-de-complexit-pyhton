import secrets
from utils import get_all_characters

def generate_password(length=12):
    lowercase, uppercase, digits, special = get_all_characters()

    all_chars = lowercase + uppercase + digits + special

    password = ''.join(secrets.choice(all_chars) for _ in range(length))

    return password