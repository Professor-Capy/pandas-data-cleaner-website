import pandas as pd

# the main function
def clean_df(df, ops):
    changelog = []
    for op_name, op_func in PIPELINE_ORDER: # find PIPELINE_ORDER's definition at the bottom
        if op_name in ops:
            df, change = op_func(df)
            changelog.append(change)
    return df, changelog

# OPERATION FUNCTIONS

def normalize_headers(df):
    new_cols = []
    changes = 0
    for col in df.columns:
        clean_col = str(col).strip().lower().replace(' ', '_')
        if clean_col != str(col):
            changes += 1
        new_cols.append(clean_col)
    df.columns = new_cols
    return df, f"Formatted {changes} column header(s) to snake_case."

def trim_whitespace(df):
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    changes = 0
    for col in text_cols:
        old_col = df[col].astype("string")
        new_col = old_col.str.strip().replace('', pd.NA)
        df[col] = new_col
        if not new_col.equals(old_col):
            changes += 1
    return df, f"Stripped {changes} column(s) of trailing whitespaces."

def drop_empty_rows(df):
    pre_drop_rows, pre_drop_cols = df.shape
    df = df.dropna(how="all").dropna(axis=1, how="all")
    dropped_rows = pre_drop_rows - df.shape[0]
    dropped_cols = pre_drop_cols - df.shape[1]
    return df, f"Dropped {dropped_rows} rows and {dropped_cols} column(s) that were completely empty."  

def clean_numeric(df):
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    changes = 0
    for col in text_cols:
        stripped = df[col].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
        num_col = pd.to_numeric(stripped, errors="coerce")
        if df[col].notna().sum() > 0 and df[col].notna().sum() == num_col.notna().sum():
            df[col] = num_col
            changes += 1
    return df, f"Cleaned {changes} numeric instance(s)."

def standardize_dates(df):
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    changes = 0
    for col in text_cols:
        old_col = df[col].copy()
        date_col = pd.to_datetime(df[col], errors="coerce", format="mixed")
        if df[col].notna().sum() > 0 and df[col].notna().sum() == date_col.notna().sum():
            df[col] = date_col.dt.strftime("%Y-%m-%d")
            changes += 1
    return df, f"Standardized {changes} instance(s) of dates."

def normalize_case(df):
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    changes = 0
    for col in text_cols:
        old_col = df[col].copy()
        new_col = df[col].str.lower()
        df[col] = new_col
        if not new_col.equals(old_col):
            changes += 1
    return df, f"Normalized {changes} instance(s) of case anomaly."

def drop_na(df):
    pre_drop_rows = len(df)
    df = df.dropna()
    dropped_rows = pre_drop_rows - len(df)
    return df, f"Dropped {dropped_rows} row(s) with empty columns."

def fill_na_defaults(df):
    num_cols = df.select_dtypes(include="number").columns
    changes = int(df.isna().sum().sum())
    for col in df.columns:
        if col in num_cols:
            df[col] = df[col].fillna(0)
        else:
            df[col] = df[col].fillna("Unknown")
    return df, f"Filled {changes} missing cell(s) with default values."
            

def drop_duplicates(df):
    pre_drop_rows = len(df)
    df = df.drop_duplicates()
    dropped_rows = pre_drop_rows - len(df)
    return df, f"Dropped {dropped_rows} duplicate row(s)."


PIPELINE_ORDER = (
    ("normalize_headers", normalize_headers),
    ("trim_whitespace", trim_whitespace),    
    ("drop_empty_rows", drop_empty_rows),
    ("clean_numeric", clean_numeric),
    ("standardize_dates", standardize_dates),
    ("normalize_case", normalize_case),
    ("drop_na", drop_na),
    ("fill_na_defaults", fill_na_defaults),
    ("drop_duplicates", drop_duplicates)
)
