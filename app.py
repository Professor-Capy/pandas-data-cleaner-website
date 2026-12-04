from flask import Flask, render_template, redirect, request
from helpers import apology

app = Flask(__name__)

# Defining constants
CLEANING_OPERATIONS = (
    ("drop_duplicates", "Remove duplicate rows"),
    ("trim_whitespace", "Trim leading and trailing whitespace"),
    ("normalize_headers", "Normalize column headers to snake_case"),
    ("drop_empty_rows", "Drop completely empty rows and columns"),
    ("drop_na", "Drop rows with any missing values (NaN)"),
    ("fill_na_zero", "Fill missing numeric values with 0"),
    ("fill_na_unknown", "Fill missing text values with 'Unknown'"),
    ("clean_numeric", "Strip currency symbols ($) and commas from numbers"),
    ("standardize_dates", "Standardize date columns to YYYY-MM-DD"),
    ("normalize_case", "Standardize text columns to lowercase"),
)
VALID_FTYPES = ("csv", "xlsx")

# GET only route
@app.route("/")
def index():
    return render_template("index.html", ops=CLEANING_OPERATIONS)

@app.route("/clean", methods=["POST"])
def clean():
    # returns a FileStorage object
    file = request.files.get("userFile")
    if not file or file.filename == "":
        return apology(error_text="please upload a file")
    return redirect("/")