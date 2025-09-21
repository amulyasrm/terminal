import os
from flask import Flask, render_template, request, jsonify
from core.executor import CommandExecutor

# ----------------------------
# Initialize Flask and Executor
# ----------------------------
app = Flask(__name__)
executor = CommandExecutor()

# ----------------------------
# Sandbox folder (safe)
# ----------------------------

# ----------------------------
# Routes
# ----------------------------

# Main page
@app.route("/")
def index():
    return render_template("index.html")

# Normal command execution
@app.route("/run", methods=["POST"])
def run():
    data = request.json
    cmd = data.get("command", "")
    output = executor.execute(cmd)
    return jsonify({"output": output})

# Autocomplete placeholder (optional)
@app.route("/autocomplete", methods=["POST"])
def autocomplete():
    data = request.json
    text = data.get("text", "")
    suggestions = executor.autocomplete(text)
    return jsonify({"suggestions": suggestions})

# ----------------------------
# Run Flask app
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
