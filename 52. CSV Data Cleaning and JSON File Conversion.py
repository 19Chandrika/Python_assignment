# 52. CSV Data Cleaning and JSON File Conversion
import csv
import json

# 1. Store CSV data as a multiline string
csv_data = """name,age,salary,join_date
John,25,50000,2022-01-15
Alice,30,60000,2021-05-20
Bob,,45000,2023-03-10
David,28,Unknown,2022-08-12
Emma,abc,55000,2020-11-05
Peter,35,70000,2021-09-18
"""

# 2. Split CSV data into lines
lines = csv_data.splitlines()

# 3. Read records using DictReader
reader = csv.DictReader(lines)

# 4. Create an empty list
cleaned_records = []
for row in reader:
    # Remove whitespace
    name = row["name"].strip()
    age = row["age"].strip()
    salary = row["salary"].strip()
    join_date = row["join_date"].strip()

    # 5. Skip missing or invalid values
    if not age or not salary or salary == "Unknown":
        continue

    try:
        # 6. Convert data types
        age = int(age)
        salary = float(salary)

    except ValueError:
        continue

    # 7. Reconstruct the schema
    employee = {
        "name": name,
        "age": age,
        "salary": salary,
        "join_date": join_date
    }

    # 8. Store valid records
    cleaned_records.append(employee)

# 9. Write cleaned data into JSON file
with open("cleaned_data.json", "w") as file:
    json.dump(cleaned_records, file, indent=2)
print("Cleaned records:")
print(json.dumps(cleaned_records, indent=2))
print("\nJSON file created successfully!")