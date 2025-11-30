from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    text = request.form["text"]
    vowels = "aeiouAEIOU"

    count = sum(1 for ch in text if ch in vowels)

    result = f"Total vowels: {count}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
