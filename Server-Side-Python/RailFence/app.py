from flask import Flask, render_template, request

app = Flask(__name__)

def encryptRailFence(text, key):
    rail = [['\n' for _ in range(len(text))] for _ in range(key)]
    dir_down = False
    row, col = 0, 0
    for i in range(len(text)):
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        rail[row][col] = text[i]
        col += 1
        row += 1 if dir_down else -1
    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])
    return "".join(result)

def decryptRailFence(cipher, key):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        result.append(rail[row][col])
        col += 1
        row += 1 if dir_down else -1
    return "".join(result)

@app.route("/", methods=["GET", "POST"])
def index():
    original_text = rails = result = message = result_label = ""

    if request.method == "POST":
        original_text = request.form.get("text", "").strip()
        rails = request.form.get("rails", "").strip()
        action = request.form.get("action", "")

        if not original_text and not rails:
            message = "Please enter the text and number of rails."
        elif not original_text:
            message = "Please enter the text."
        elif not rails:
            message = "Please enter the number of rails."
        else:
            try:
                key = int(rails)
                if key <= 1:
                    message = "Number of rails must be greater than 1."
                else:
                    processed_text = "".join(original_text.split()).upper()
                    if action == "encrypt":
                        result = encryptRailFence(processed_text, key)
                        result_label = "Encrypted Text"
                    elif action == "decrypt":
                        result = decryptRailFence(processed_text, key)
                        result_label = "Decrypted Text"
            except ValueError:
                message = "Number of rails must be a valid number."

    return render_template("index.html", text=original_text, rails=rails,
                           result=result, message=message, result_label=result_label)

if __name__ == "__main__":
    app.run(debug=True, port=5002)
