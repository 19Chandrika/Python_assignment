# 58. Automated Course Project Team Allocation# Accept student names
students = input("Enter student names separated by commas: ").split(",")
students = [name.strip() for name in students]

# Accept number of teams
n = int(input("Enter number of teams: "))

if n <= 0 or n > len(students):
    print("Invalid number of teams")

else:
    # Create empty teams
    teams = [[] for i in range(n)]

    # Allocate students to teams
    for i in range(len(students)):
        teams[i % n].append(students[i])

    # Display teams
    print("\nProject Team Allocation:")

    for i in range(n):
        print("Team", i + 1, ":", teams[i])