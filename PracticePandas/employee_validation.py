def validate_salary(df):
    return (df["salary"] > 0).all()

def validate_employees(df):
    return (df["employee_id"].notna().all() and df["employee_id"].is_unique)

def validate_not_null(df, column):
    return df[column].notna().all()