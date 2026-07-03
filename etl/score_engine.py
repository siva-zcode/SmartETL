def calculate_score_breakdown(df, issues):
    total_rows = len(df)

    # ---------------- COMPLETENESS ----------------
    missing_cells = df.isnull().sum().sum()
    total_cells = df.shape[0] * df.shape[1]
    completeness = 100 - (missing_cells / total_cells) * 100
    completeness = max(0, round(completeness, 2))

    # ---------------- VALIDITY ----------------
    invalid_email = len(issues.get("invalid_emails", []))
    invalid_phone = len(issues.get("invalid_phones", []))
    invalid_amount = len(issues.get("negative_amounts", []))

    invalid_total = invalid_email + invalid_phone + invalid_amount
    validity = 100 - (invalid_total / total_rows) * 100
    validity = max(0, round(validity, 2))

    # ---------------- CONSISTENCY ----------------
    duplicates = df.duplicated().sum()
    consistency = 100 - (duplicates / total_rows) * 100
    consistency = max(0, round(consistency, 2))

    # ---------------- ACCURACY (proxy logic) ----------------
    # (We approximate accuracy using clean numeric validity)
    accuracy_penalty = 0

    if "Amount" in df.columns:
        negative = (df["Amount"] < 0).sum()
        accuracy_penalty += negative

    accuracy = 100 - (accuracy_penalty / total_rows) * 100
    accuracy = max(0, round(accuracy, 2))

    # ---------------- OVERALL SCORE ----------------
    overall = round((completeness + validity + consistency + accuracy) / 4, 2)

    return {
        "completeness": completeness,
        "validity": validity,
        "consistency": consistency,
        "accuracy": accuracy,
        "overall": overall
    }