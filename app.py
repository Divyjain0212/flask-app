from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello from AWS!"

@app.route("/health")
def health():
    return "Working Fine!"

app.run(debug=True,port=3000)