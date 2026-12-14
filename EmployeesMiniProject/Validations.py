import pandas as pd


def mandatory_field(df,column_name):
    return df[column_name].notna()

def unique_field(df,column_name):
    return ~df[column_name].duplicated(keep=False)

def column_positive(df,column_name):
    return (df[column_name] > 0)

def column_range(df,column_name,min_value,max_value):
    return (df[column_name] >= min_value) & (df[column_name] <= max_value)

def allowed_values(df,column_name,allowed_values):
    return df[column_name].isin(allowed_values)

def date_validity(df,column_name):
    return pd.to_datetime(df[column_name], format = "%Y-%m-%d", errors = "coerce").notna()

def strip_whitespace(df,column_name):
    return df[column_name].str.strip()