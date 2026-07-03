def generate_ai_insights(df, issues, score):
    insights = []

    total_rows = len(df)

    email_issues = len(issues["invalid_emails"])
    phone_issues = len(issues["invalid_phones"])
    negative_amt = len(issues["negative_amounts"])

    # Business interpretation layer
    if email_issues > 0:
        insights.append(
            f"{email_issues} invalid emails detected (~{round(email_issues/total_rows*100,2)}%). "
            "This may lead to failed customer communications and marketing inefficiency."
        )

    if phone_issues > 0:
        insights.append(
            f"{phone_issues} invalid phone numbers found. "
            "This impacts customer contactability and CRM reliability."
        )

    if negative_amt > 0:
        insights.append(
            f"{negative_amt} transactions with negative values detected. "
            "This may indicate data entry errors or refund inconsistencies."
        )

    if score < 70:
        insights.append(
            "Overall data quality is below acceptable threshold. "
            "Dataset is not production-ready for analytics or reporting."
        )
    else:
        insights.append(
            "Data quality is acceptable for downstream analytics after minor cleanup."
        )

    return "\n\n".join(insights)