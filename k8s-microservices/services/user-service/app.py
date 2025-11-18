# simple Flask JSON microservice
from flask import Flask, jsonify
import os

app = Flask(__name__)
VERSION = os.getenv("VERSION", "v1")

@app.route("/health")
def health():
    return jsonify(status="ok", service="user", version=VERSION)

@app.route("/users")
def users():
    return jsonify(users=[{"id":1,"name":"Alice"},{"id":2,"name":"Bob"}], version=VERSION)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)