import pandas as pd


def compare_data(raw_df, cleaned_df):

    comparison = []

    common_columns = raw_df.columns.intersection(cleaned_df.columns)

    for col in common_columns:

        for i in range(min(len(raw_df), len(cleaned_df))):

            before = raw_df.iloc[i][col]
            after = cleaned_df.iloc[i][col]

            if pd.isna(before):
                before = "NaN"

            if pd.isna(after):
                after = "NaN"

            if str(before) != str(after):

                comparison.append({
                    "Row": i,
                    "Column": col,
                    "Before": before,
                    "After": after,
                    "Status": "✅ Fixed"
                })

    return pd.DataFrame(comparison)