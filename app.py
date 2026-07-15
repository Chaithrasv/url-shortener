from flask import Flask
import socket
import os

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Demo</title>
    </head>
    <body>
        <h1>DevOps CI/CD Demo</h1>
        <hr>
        <h3>Application Status : Running</h3>
        <p><b>Version :</b> {VERSION}</p>
        <p><b>Hostname :</b> {socket.gethostname()}</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return {
        "status": "UP",
        "version": VERSION
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)