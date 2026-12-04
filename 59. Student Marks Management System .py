# 59. Student Marks Management System 
class InvalidMarksError(Exception):
    pass
while True:
    try:
        # Accept student details
        name = input("Enter student name: ")

        # Validate name using assert
        assert name.strip() != "", "Student name cannot be empty"

        marks = float(input("Enter student marks: "))

        # Validate marks
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        # Store valid records in file
        with open("student_records.txt", "a") as file:
            file.write(f"Name: {name}, Marks: {marks}\n")

        print("Student record saved successfully!")

    except AssertionError as e:
        print("Error:", e)

    except ValueError:
        print("Error: Marks must be numeric")

    except InvalidMarksError as e:
        print("Error:", e)

    finally:
        print("Record processing completed.")

    # Ask whether to continue
    choice = input("Do you want to enter another record? (yes/no): ")

    if choice.lower() != "yes":
        break
print("Student Marks Management System closed.")