from flask import Flask, render_template, request

app = Flask(__name__)

# ── Monoalphabetic ──────────────────────────────────────
import string

def mono_encrypt(text, key):
    key = key.upper()
    table = str.maketrans(string.ascii_uppercase, key)
    result = ""
    for ch in text:
        if ch.isalpha():
            upper = ch.upper().translate(table)
            result += upper if ch.isupper() else upper.lower()
        else:
            result += ch
    return result

def mono_decrypt(text, key):
    key = key.upper()
    table = str.maketrans(key, string.ascii_uppercase)
    result = ""
    for ch in text:
        if ch.isalpha():
            upper = ch.upper().translate(table)
            result += upper if ch.isupper() else upper.lower()
        else:
            result += ch
    return result

# ── Rail Fence ───────────────────────────────────────────
def rail_fence_encrypt(text, key):
    rail = [['\n'] * len(text) for _ in range(key)]
    dir_down, row, col = False, 0, 0
    for i in range(len(text)):
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        rail[row][col] = text[i]
        col += 1
        row += 1 if dir_down else -1
    return "".join(ch for r in rail for ch in r if ch != '\n')

def rail_fence_decrypt(cipher, key):
    rail = [['\n'] * len(cipher) for _ in range(key)]
    dir_down, row, col = None, 0, 0
    for i in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1
    idx = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and idx < len(cipher):
                rail[i][j] = cipher[idx]
                idx += 1
    result, row, col = [], 0, 0
    for i in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        result.append(rail[row][col])
        col += 1
        row += 1 if dir_down else -1
    return "".join(result)

# ── Diffie-Hellman ───────────────────────────────────────
def mod_exp(base, exp, mod):
    result, base = 1, base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp //= 2
        base = (base * base) % mod
    return result

# ── Routes ───────────────────────────────────────────────
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/monoalphabetic", methods=["GET", "POST"])
def monoalphabetic():
    text = key = result = message = result_label = ""
    if request.method == "POST":
        text = request.form.get("text", "").strip()
        key = request.form.get("key", "").strip().upper()
        action = request.form.get("action", "")
        if not text and not key:
            message = "Please enter the text and key."
        elif not text:
            message = "Please enter the text."
        elif not key:
            message = "Please enter the key."
        elif len(key) != 26 or not key.isalpha() or len(set(key)) != 26:
            message = "Key must be 26 unique letters (a permutation of A-Z)."
        else:
            if action == "encrypt":
                result, result_label = mono_encrypt(text, key), "Encrypted Text"
            else:
                result, result_label = mono_decrypt(text, key), "Decrypted Text"
    return render_template("monoalphabetic.html", text=text, key=key,
                           result=result, message=message, result_label=result_label)

@app.route("/railfence", methods=["GET", "POST"])
def railfence():
    text = rails = result = message = result_label = ""
    if request.method == "POST":
        text = request.form.get("text", "").strip()
        rails = request.form.get("rails", "").strip()
        action = request.form.get("action", "")
        if not text and not rails:
            message = "Please enter text and number of rails."
        elif not text:
            message = "Please enter the text."
        elif not rails:
            message = "Please enter the number of rails."
        else:
            try:
                key = int(rails)
                if key <= 1:
                    message = "Rails must be greater than 1."
                else:
                    processed = "".join(text.split()).upper()
                    if action == "encrypt":
                        result, result_label = rail_fence_encrypt(processed, key), "Encrypted Text"
                    else:
                        result, result_label = rail_fence_decrypt(processed, key), "Decrypted Text"
            except ValueError:
                message = "Rails must be a valid number."
    return render_template("railfence.html", text=text, rails=rails,
                           result=result, message=message, result_label=result_label)

@app.route("/diffiehellman", methods=["GET", "POST"])
def diffiehellman():
    p = g = a = b = ""
    result = {}
    message = ""
    if request.method == "POST":
        p = request.form.get("p", "").strip()
        g = request.form.get("g", "").strip()
        a = request.form.get("a", "").strip()
        b = request.form.get("b", "").strip()
        if not p or not g or not a or not b:
            message = "Please enter all values."
        else:
            try:
                p, g, a, b = int(p), int(g), int(a), int(b)
                A = mod_exp(g, a, p)
                B = mod_exp(g, b, p)
                result = {"A": A, "B": B, "key1": mod_exp(B, a, p), "key2": mod_exp(A, b, p)}
            except:
                message = "Invalid input, use numbers only."
    return render_template("diffiehellman.html", p=p, g=g, a=a, b=b,
                           result=result, message=message)

if __name__ == "__main__":
    app.run(debug=True)
