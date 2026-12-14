import pandas as pd

data = {
    "employee_id": [101, 102, 103, 104, 105],
    "employee_name": ["Arun", "Priya", "Ravi", "Sneha", "Kiran"],
    "department": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": ["AB", 45000, 60000, -5000, 40000],
    "joining_date": [
        "2024-01-15",
        "2024-02-20",
        "2024-03-10",
        "invalid",
        "2024-05-15"
    ]
}

df = pd.DataFrame(data)
'''
assert df["employee_id"].notna().all()
assert df["employee_id"].is_unique
assert df["salary"].notna().all()
assert (df["salary"] > 0).all()
assert df["joining_date"].notna().all()
'''
results = {}

results["Employee ID not missing"] = (
    df["employee_id"].notna().all()
)

results["Employee IDs unique"] = (
    df["employee_id"].is_unique
)

results["Employee names not missing"] = (
    df["employee_name"].notna().all()
)

results["Salary numeric"] = (
    pd.api.types.is_numeric_dtype(df["salary"])
)

#results["Salary positive"] = (
 #   (df["salary"] > 0).all()
#)

results["Valid joining dates"] = (
    df["joining_date"].notna().all()
)

for rule, passed in results.items():
    status = "PASS" if passed else "FAIL"
    print(rule, ":", status)

report = pd.DataFrame(results.items(), columns=["Rule", "Status"])
print(report)

'''
report = pd.DataFrame(
    [
        {"validation": rule,
         "status": "PASS" if passed else "FAIL"}
        for rule, passed in results.items()
    ]
)

print(report)
'''