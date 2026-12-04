from flask import Flask, render_template, redirect, request

app = Flask(__name__)

# GET only route
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/clean", methods=["POST"])
def clean():
    pass