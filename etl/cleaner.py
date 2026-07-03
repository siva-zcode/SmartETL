import pandas as pd

def clean_data(df):
    df = df.copy()

    # Remove duplicates
    df = df.drop_duplicates()

    # Fix missing values safely
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()

    # BUSINESS RULE CLEANING
    if "Amount" in df.columns:
        df = df[df["Amount"] >= 0]   # remove invalid business rows

    return df