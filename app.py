from flask import Flask, render_template, request
from cryptography.fernet import Fernet

app = Flask(__name__)

# AES key (temporary)
key = Fernet.generate_key()
cipher = Fernet(key)

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        text = request.form["text"]
        method = request.form["method"]
        action = request.form["action"]

        if method == "caesar":
            shift = int(request.form.get("shift", 0))
            if action == "encrypt":
                result = caesar_encrypt(text, shift)
            else:
                result = caesar_decrypt(text, shift)

        elif method == "aes":
            try:
                if action == "encrypt":
                    result = cipher.encrypt(text.encode()).decode()
                else:
                    result = cipher.decrypt(text.encode()).decode()
            except:
                result = "⚠️ Invalid input for decryption"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)