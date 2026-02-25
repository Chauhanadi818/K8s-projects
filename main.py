from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello test 1 app"

app.run(host="0.0.0.0", port=5000)