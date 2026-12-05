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

def clean_df(df, ops):
    pass


