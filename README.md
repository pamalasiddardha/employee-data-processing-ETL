# Employee Data Processing ETL Pipeline Using Python

## Project Overview
This project implements a basic ETL (Extract, Transform, Load) pipeline using Python. It processes raw employee data by cleaning invalid values, removing duplicate records, transforming salary information, sorting employees, and generating department-wise salary summaries.

## ETL Workflow

### 1. Extract
- Read raw employee records from a JSON file using Python's `json` module.

### 2. Data Cleaning
- Handle missing salary values.
- Replace invalid salary values with 0.
- Convert numeric string salaries into integers.
- Replace empty department values with "Not Assigned".

### 3. Deduplication
- Identify duplicate employee records using employee ID.
- Keep the first occurrence of each employee.

### 4. Data Transformation
- Calculate annual salary from monthly salary.
- Exclude employees with zero salary.

### 5. Sorting
- Sort employees by annual salary in descending order.

### 6. Grouping and Aggregation
- Group employees by department.
- Calculate total annual payroll.
- Calculate employee count.
- Calculate average annual salary.

### 7. Load
- Save the final department-wise summary into a JSON output file.

## Technologies Used
- Python
- JSON
- Git
- GitHub

## Project Structure

```text
employee-data-processing-etl/
│
├── data/
│   └── raw_employees.json
│
├── output/
│   └── department_summary.json
│
├── main.py
├── requirements.txt
└── README.md

```

## How to Run

1. Clone this repository.
2. Make sure Python is installed.
3. Open the project directory.
4. Run the following command:

```bash
python main.py
```

The processed department summary will be saved in the `output` directory.

## Learning Outcomes
- Practised Python data cleaning and transformation.
- Implemented duplicate detection using nested loops.
- Worked with Python lists and dictionaries.
- Used sorting with lambda functions.
- Implemented department-wise aggregation.
- Practised reading and writing JSON files.

## Project Purpose
This is a beginner-level hands-on project developed to strengthen Python programming and understand fundamental ETL concepts used in Data Engineering.

## Author
Siddhartha
