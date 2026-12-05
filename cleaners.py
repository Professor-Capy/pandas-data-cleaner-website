import pandas as pd

PIPELINE_ORDER = (
    ("normalize_headers", normalize_headers),
    ("drop_empty_rows", drop_empty_rows),
    ("trim_whitespace", trim_whitespace),
    ("clean_numeric", clean_numeric),
    ("standardize_dates", standardize_dates),
    ("normalize_case", normalize_case),
    ("drop_na", drop_na),
    ("fill_na_defaults", fill_na_defaults),
    ("drop_duplicates", drop_duplicates),
)

# the main function
def clean_df(df, ops):
    changelog = []
    for op_name, op_func in PIPELINE_ORDER:
        if op_name in ops:
            new_df, change = op_func(df)
            changelog.append(change)
    return new_df, changelog

# OPERATION FUNCTIONS

def normalize_headers(df):
    new_cols = []
    changes = 0
    for col in df.column:
        clean_col = str(col).strip().lower().replace(' ', '_')
        if clean_col != str(col):
            changes += 1
        new_cols.append(clean_col)
    df.columns = new_cols
    return df, f"Changed {changes} column headers to snake_case."

def drop_empty_rows(df):
    pass

def trim_whitespace(df):
    pass

def clean_numeric(df):
    pass

def standardize_dates(df):
    pass

def normalize_case(df):
    pass

def drop_na(df):
    pass

def fill_na_defaults(df):
    pass

def drop_duplicates(df):
    pass





