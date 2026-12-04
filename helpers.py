# Helper file, will be imported into app.py

from flask import render_template

def apology(error_code=400, error_text="Something went wrong"):
    return render_template("apology.html", error_code=error_code, error_text=error_text), error_code