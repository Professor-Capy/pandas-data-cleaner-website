from flask import Flask, render_template, redirect, requests

app = Flask("__app__")

app.route("/", methods=["GET","POST"])
def index():
    if requests.method == "POST":
        pass
    else: # aka elif requests.method == "GET"
        return render_template("index.html")