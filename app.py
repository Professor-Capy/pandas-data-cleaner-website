import os
import uuid
from flask import Flask, render_template, redirect, request, send_file
import pandas as pd
from helpers import apology
from cleaners import clean_df

app = Flask(__name__)
# set max file size to 10 MB
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024 

# Defining constants
CLEANING_OPERATIONS = (
    ("drop_duplicates", "Remove duplicate rows"),
    ("trim_whitespace", "Trim leading and trailing whitespace"),
    ("normalize_headers", "Normalize column headers to snake_case"),
    ("drop_empty_rows", "Drop completely empty rows and columns"),
    ("clean_numeric", "Strip currency symbols ($) and commas from numbers"),
    ("standardize_dates", "Standardize date columns to YYYY-MM-DD"),
    ("normalize_case", "Standardize text columns to lowercase"),
)
MISSING_VALUE_OPTIONS = (
    ("keep", "Keep missing values as-is"),
    ("drop_na", "Drop rows with any missing values (NaN)"),
    ("fill_na_defaults", "Fill missing values (0 for numbers, 'Unknown' for text)"),
)
VALID_MISSING_OPERATIONS = tuple(op[0] for op in MISSING_VALUE_OPTIONS)
VALID_OPERATIONS = tuple(op[0] for op in CLEANING_OPERATIONS)
VALID_FTYPES = ("csv", "xlsx")

# too great file size error
@app.errorhandler(413)
def oversize_error(error):
    return apology(error_code=413, error_text="Please upload files of no larger than 10 MB.")

# GET only route
@app.route("/")
def index():
    return render_template("index.html", ops=CLEANING_OPERATIONS, missing_ops=MISSING_VALUE_OPTIONS)

@app.route("/clean", methods=["POST"])
def clean():
    # VALIDATE DATA
    # returns a FileStorage object
    file = request.files.get("userFile")
    # check whether file was given
    if not file or file.filename == "":
        return apology(error_text="Please upload a file.")
    # check whether file has extension
    if not '.' in file.filename:
        return apology(error_text="Please do not upload extensionless files.")
    # get ftype (file type)
    ftype = file.filename.rsplit('.', 1)[-1].lower()
    # check whether ftype is good
    if not ftype in VALID_FTYPES:
        return apology(error_text="Please only upload files of type .csv or .xlsx.")
    # get ops
    ops = request.form.getlist("operations")
    # check whether ops is good
    for op in ops:
        if not op in VALID_OPERATIONS and not op in VALID_MISSING_OPERATIONS:
            return apology(error_text="Please only check valid cleaning operations.")
    missing_op = tuple(op for op in ops if op in VALID_MISSING_OPERATIONS)
    if len(missing_op) != 1:
        return apology(error_text="Please select a missing value operation.")
    # get otype (output type)
    otype = request.form.get("ftype") 
    # check whether otype is good
    if not otype in VALID_FTYPES:
        return apology(error_text="Please only select valid output file types.")

    # ACTUAL CLEANING
    # turn stuff into dataframe
    try:
        if ftype == "csv":
            df = pd.read_csv(file)
        else: # aka elif ftype == "xlsx":
            df = pd.read_excel(file)
    except Exception:
        return apology(error_text="Could not read file. Please ensure it is a valid CSV or Excel spreadshet.")

    # check whether df is empty
    if df.empty:
        return apology(error_text="The uploaded spreadsheet is empty.")

    # get data before cleaning df
    before_shape = df.shape
    # pass work to cleaners.py
    cleaned_df, changelog = clean_df(df, ops)
    # get data after cleaning df
    after_shape = cleaned_df.shape

    preview_cols = list(cleaned_df.columns)
    preview_rows = cleaned_df.head(20).fillna("").values.tolist()

    # create file using uuid
    file_id = f"{uuid.uuid4().hex}.{otype}"
    file_path = os.path.join("/tmp", file_id)

    if otype == "csv":
        cleaned_df.to_csv(file_path, index=False)
    else: # aka elif otype == "xlsx":
        cleaned_df.to_excel(file_path, index=False)

    return render_template("results.html", changelog=changelog, file_id=file_id, before_shape=before_shape,
    after_shape=after_shape, preview_cols=preview_cols, preview_rows=preview_rows)
    

    @app.route("/download/<file_id>")
    def download(file_id):
        safe_name = os.path.basename(file_id)
        file_path = os.path.join("/tmp", safe_name)

        # deal with cheeky users
        if safe_name != file_id or not os.path.exists(file_id):
            return apology(error_code=404, error_text="File not found. Please re-upload your spreadsheet.")
        return send_file(file_path, as_attachment=True, download_name=f"cleaned_{safe_name}")
    