from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Nurahad AI Trading Bot</h1>
    <h2>Server is running!</h2>
    <p>Quotex Signal System: Under Development</p>
    <p>Signal: WAIT</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "bot": "Nurahad AI Trading Bot",
        "signal": "WAIT"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
