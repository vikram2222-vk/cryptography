from flask import Flask, render_template, request

app = Flask(__name__)

def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

@app.route("/", methods=["GET", "POST"])
def index():
    text = shift = result = message = result_label = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        shift = request.form.get("shift", "").strip()
        action = request.form.get("action", "")

        if not text and not shift:
            message = "Please enter the text and shift value."
        elif not text:
            message = "Please enter the text."
        elif not shift:
            message = "Please enter the shift value."
        else:
            try:
                shift_num = int(shift)
                if action == "encrypt":
                    result = caesar_encrypt(text, shift_num)
                    result_label = "Encrypted Text"
                elif action == "decrypt":
                    result = caesar_decrypt(text, shift_num)
                    result_label = "Decrypted Text"
            except ValueError:
                message = "Shift value must be a number."

    return render_template("index.html", text=text, shift=shift,
                           result=result, message=message, result_label=result_label)

if __name__ == "__main__":
    app.run(debug=True)
