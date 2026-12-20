from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to ClientOps</h1>
    <h2>Multi-Account AWS Monitoring Platform</h2>
    <p>ClientOps application is running successfully.</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "application": "ClientOps",
        "status": "healthy",
        "message": "Application is running"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
