from flask import Flask, jsonify
import config

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "service": config.SERVICE_NAME,
        "environment": config.ENV,
        "version": config.VERSION
    })

@app.route("/health")
def health():
    return jsonify({"status": "OK"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

