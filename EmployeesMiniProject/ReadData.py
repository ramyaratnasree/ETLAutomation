import pandas as pd
from Validations import mandatory_field, unique_field, column_positive, column_range, allowed_values, date_validity, strip_whitespace

Employee_Data = pd.read_excel("EmployeesMiniProject/employee_data_qa_practice.xlsx", sheet_name="Employee_Data")

validations = {
    "Employee ID is mandatory": mandatory_field(Employee_Data,"employee_id"),
    "Employee ID is unique": unique_field(Employee_Data,"employee_id"),
    "Employee Name is mandatory": mandatory_field(Employee_Data,"employee_name"),
    "Email is mandatory": mandatory_field(Employee_Data,"email"),
    "Email is unique": unique_field(Employee_Data,"email"),
    "Age is within range": column_range(Employee_Data,"age", 18, 65),
    "Salary is positive": column_positive(Employee_Data,"salary"),
    "Department is valid": allowed_values(Employee_Data,"department", ["HR", "IT", "Finance","Sales","Operations"]),
    "Employment status is valid": allowed_values(Employee_Data,"employment_status", ["Active", "Inactive","On Leave"]),
    "Joining Date is valid": date_validity(Employee_Data,"joining_date"),
}

report_data = []
for rule_name,result in validations.items():
    failed_count = (~result).sum()
    if failed_count > 0:
        status = "Failed"
    else:
        status = "Passed"
    report_data.append({"Rule Name": rule_name, "Status": status, "Failed Count": failed_count})

report_df = pd.DataFrame(report_data)

with open("EmployeesMiniProject/validation_report.csv", "w") as f:
    report_df.to_csv(f, index=False)