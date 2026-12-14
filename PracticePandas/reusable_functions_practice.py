import pandas as pd
import employee_validation as ev

df = pd.DataFrame({
    "employee_id": [101, 102, 103,None],
    "name": ["Anu", "Ravi", "Meena","Priya"],
    "salary": [30000, 40000, 50000, -5000]
})

id_result = ev.validate_not_null(df, "employee_id")
name_result = ev.validate_not_null(df,"name")
salary_result = ev.validate_not_null(df,"salary")


print("Employee ID validation passed.") if id_result else print("Employee ID validation failed.")
print("Name validation passed.") if name_result else print("Name validation failed.")
print("Salary validation passed.") if salary_result else print("Salary validation failed.")