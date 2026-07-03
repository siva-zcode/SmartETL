import pandas as pd
import re
from config.rules import RULES


def validate_data(df):

    issues = {
        "invalid_emails": [],
        "invalid_phones": [],
        "negative_amounts": [],
        "missing_values": []
    }

    df = df.copy()

    # ---------------- EMAIL VALIDATION ----------------
    if "Email" in df.columns:

        email_pattern = RULES["Email"]["pattern"]

        email_series = df["Email"].astype(str)

        invalid_email_mask = ~email_series.str.match(email_pattern, na=False)

        issues["invalid_emails"] = df[invalid_email_mask].index.tolist()

    # ---------------- PHONE VALIDATION ----------------
    if "Phone" in df.columns:

        phone_series = df["Phone"].astype(str)

        expected_len = RULES["Phone"]["length"]

        invalid_phone_mask = (
            ~phone_series.str.isdigit()
            | (phone_series.str.len() != expected_len)
        )

        issues["invalid_phones"] = df[invalid_phone_mask].index.tolist()

    # ---------------- AMOUNT VALIDATION ----------------
    if "Amount" in df.columns:

        amount_series = pd.to_numeric(df["Amount"], errors="coerce")

        min_value = RULES["Amount"]["minimum"]

        invalid_amount_mask = amount_series < min_value

        issues["negative_amounts"] = df[invalid_amount_mask.fillna(False)].index.tolist()

    # ---------------- MISSING VALUES ----------------
    issues["missing_values"] = df[df.isnull().any(axis=1)].index.tolist()

    return issues