from flask import Flask,render_template
import random

app = Flask(__name__)

@app.route("/home")
def hello_world():
    return render_template("index.html")

@app.route("/")
def ll_world():
    return render_template("index.html")

@app.route("/secret")
def secret():
    return render_template("index2.html")

app.run(debug=True)