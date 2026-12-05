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
def clean_df(df, ops) -> tuple:
    changelog = []
    for op_name, op_func in PIPELINE_ORDER:
        if op_name in ops:
            new_df, change = op_func(df)
            changelog.append(change)
    return (new_df, changelog)






