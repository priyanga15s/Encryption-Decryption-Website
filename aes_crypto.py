import base64
from cryptography.fernet import Fernet
from hashlib import sha256


def generate_key(password):
    return base64.urlsafe_b64encode(sha256(password.encode()).digest())


# TEXT
def encrypt(text, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.encrypt(text.encode()).decode()


def decrypt(token, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.decrypt(token.encode()).decode()


# FILE / BYTES
def encrypt_bytes(data, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.encrypt(data)


def decrypt_bytes(data, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.decrypt(data)