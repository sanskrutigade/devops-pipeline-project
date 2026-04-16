from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = "1.0.0"
APP_NAME = "DevOps Pipeline Demo"


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the DevOps Pipeline Demo!",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "uptime": "OK"
    })


@app.route("/info")
def info():
    return jsonify({
        "app": APP_NAME,
        "version": APP_VERSION,
        "language": "Python + Flask",
        "pipeline": "GitHub Actions"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
