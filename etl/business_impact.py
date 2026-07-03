def generate_business_impact(df, issues, score):
    insights = []

    total_rows = len(df)

    email_issues = len(issues.get("invalid_emails", []))
    phone_issues = len(issues.get("invalid_phones", []))
    negative_amounts = len(issues.get("negative_amounts", []))
    missing_values = len(issues.get("missing_values", []))

    # % calculations
    email_pct = round((email_issues / total_rows) * 100, 2)
    phone_pct = round((phone_issues / total_rows) * 100, 2)
    neg_pct = round((negative_amounts / total_rows) * 100, 2)

    # ---------------- EMAIL ----------------
    if email_issues > 0:
        insights.append(
            f"""
📧 CUSTOMER COMMUNICATION RISK
- {email_issues} records ({email_pct}%) have invalid/missing emails
- Impact: Marketing campaigns may fail or bounce
- Business Risk: Reduced customer reachability and conversion loss
"""
        )

    # ---------------- PHONE ----------------
    if phone_issues > 0:
        insights.append(
            f"""
📱 CUSTOMER CONTACTABILITY RISK
- {phone_issues} records ({phone_pct}%) have invalid phone numbers
- Impact: CRM systems cannot reach customers effectively
- Business Risk: Poor customer service response rates
"""
        )

    # ---------------- FINANCIAL DATA ----------------
    if negative_amounts > 0:
        insights.append(
            f"""
💰 REVENUE DATA INCONSISTENCY
- {negative_amounts} records ({neg_pct}%) have invalid transaction amounts
- Impact: Revenue reports may be inaccurate
- Business Risk: Incorrect financial KPIs and forecasting errors
"""
        )

    # ---------------- OVERALL QUALITY ----------------
    if score < 70:
        insights.append(
            f"""
⚠️ OVERALL DATA QUALITY ALERT
- Score: {score}/100 (Below acceptable threshold)
- Impact: Dataset is NOT ready for production analytics
- Recommendation: Apply data governance rules before BI reporting
"""
        )
    else:
        insights.append(
            f"""
✅ DATA QUALITY STATUS
- Score: {score}/100
- Dataset is usable for analytics with minor cleanup
"""
        )

    return "\n".join(insights)