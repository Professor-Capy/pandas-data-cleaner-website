from flask import Flask, render_template, redirect, request

app = Flask("__app__")

app.route("/", methods=["GET","POST"])
def index():
    if request.method == "POST":
        pass
    else: # aka elif requests.method == "GET"
        return render_template("index.html")