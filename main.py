import json
 
with open("raw_data/raw_employeees.json","r") as f:
    employees=json.load(f)

# tage 1 — Data Cleaning
# - Replace None and "invalid" salaries with 0.
# - Convert numeric string salaries into integers.
# - Replace empty departments with "Not Assigned".
# - Store cleaned records in cleaned_employees.
    
cleaned_employees=[]

for i in employees:
    id=i["id"]
    name=i["name"]
    if i["salary"] is None or i["salary"]=="invalid": 
        salary=0
    else:
        salary=i["salary"]

    if type(i["salary"]) is str:
        if i["salary"].isdigit():
            salary=int(i["salary"])
        else:
            salary=0
            
    if i["department"]=="":
        department="Not Assigned"
    else:
        department=i["department"]

    cleaned_employees.append({
        "id":id,
        "name":name,
        "salary":salary,
        "department":department
    })

# print(cleaned_employees)

# Stage 2 — Deduplication
# Use cleaned_employees as input.

# Task:
# - Create unique_employees.
# - Remove duplicate records based on employee ID.
# - Keep the first occurrence.
# - Use nested loops and a found variable.
# - Do not use sets or dictionaries for duplicate detection.

unique_employees=[]
count=0
for i in cleaned_employees:
    id=i["id"]
    name=i["name"]
    salary=i["salary"]
    department=i["department"]
    
    found=False
 
    
    for un in unique_employees:
        if i["id"]==un["id"]:
            count+=1
            found=True
            break

    if found == False:
        unique_employees.append({
            "id":id,
            "name":name,
            "salary":salary,
            "department":department
        })

# print(unique_employees)
# print("cleaned_records:", len(cleaned_employees))
# print("unique_records:",len(unique_employees))
# print("duplicates_removed:",count)

# Stage 3 — Data Transformation
# Use unique_employees as input.

# Tasks:
# 1. Create transformed_employees.
# 2. Calculate annual_salary = salary * 12.
# 3. Exclude employees whose salary is 0.
# 4. Store these fields:
#    - id
#    - name
#    - department
#    - annual_salary
# 5. Calculate the total annual payroll.


transformed_employees=[]
annual_payroll=0

for i in unique_employees:

    if i["salary"]>0: 
        id=i['id']
        name=i["name"]
        department=i['department']
        annual_salary=i["salary"]*12
        annual_payroll+=annual_salary

        transformed_employees.append(
            {
                "id":id,
                "name":name,
                "department":department,
                "annual_salary":annual_salary
            }
        )
            
# print("valid employees:",len(transformed_employees))
# print("total annual_payroll:",annual_payroll)

# Stage 4 — Sorting
# Use transformed_employees as input.

# Tasks:
# 1. Create sorted_employees.
# 2. Sort employees based on annual_salary.
# 3. Arrange them in descending order (highest to lowest).
# 4. Print employee name and annual salary.

sorted_employees = sorted(
    transformed_employees,
    key=lambda a: a["annual_salary"],
    reverse=True
)

for i in sorted_employees:
    pass
    # print(i["name"],i["annual_salary"])



# Stage 5 — Grouping and Aggregation
# Now use sorted_employees as input.

# For each department, calculate:
# 1. total_annual_payroll
# 2. employee_count
# 3. average_annual_salary
# Store everything in department_summary.


department_summary=[]

for i in sorted_employees:
    department=i["department"]
    annual_salary=i["annual_salary"]
    found=False

    for j in range(len(department_summary)):

        if department_summary[j]['department']==department:
            department_summary[j]["total_annual_payroll"]+=i["annual_salary"]
            department_summary[j]["employee_count"]+=1
            found=True
            break

    if found==False:
        
        department_summary.append(
                {
                    "department":department,
                    "total_annual_payroll":annual_salary,
                    "employee_count":1
                }
            )


for i in range(len(department_summary)):
    
    total_sal=department_summary[i]['total_annual_payroll']
    
    count=department_summary[i]["employee_count"]
    
    average_salary=total_sal/count
    
    department_summary[i]["average_annual_salary"]=average_salary
            

for dept in department_summary:
    print("Department:", dept["department"])
    print("Total Salary:", dept["total_annual_payroll"])
    print("Employee Count:", dept["employee_count"])
    print("Average Salary:", dept["average_annual_salary"])
    print("----------------------")


with open("output/department_summary.json","w")as f:
    json.dump(department_summary,f,indent=4)