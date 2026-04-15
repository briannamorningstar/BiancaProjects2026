from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return """
    <h1><p>hello!</h1>
    <p>Bianca Is Beautiful!!</p>
"""