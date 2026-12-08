from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is Running!"

@app.route("/hello")
def hello():
    return "Hello Students! Docker Compose is Working!"

app.run(host="0.0.0.0", port=5000)

