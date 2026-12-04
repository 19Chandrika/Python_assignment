# 58. Automated Course Project Team Allocation
import sys
import random
import math
from collections import defaultdict
from itertools import combinations
from functools import reduce
from datetime import datetime

# Student details: Name, Department, Marks
students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 80),
    ("Anu", "Data Science", 88),
    ("Ravi", "Data Science", 75),
    ("Sneha", "Data Science", 90),
    ("Arjun", "AI", 82),
    ("Megha", "AI", 95),
    ("Varun", "AI", 76),
    ("Pooja", "Cyber Security", 89),
    ("Rohan", "Cyber Security", 84)
]

# Accept team size from command line
try:
    team_size = int(sys.argv[1])

    if team_size <= 0:
        raise ValueError

except (IndexError, ValueError):
    print("Usage: python allocation.py 3")
    sys.exit(1)

# 1. Group students by department
departments = defaultdict(list)

for name, dept, marks in students:
    departments[dept].append((name, marks))

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)
print("Allocation Date:", datetime.now().strftime("%d-%m-%Y"))

for dept, members in departments.items():

    print("\nDepartment:", dept)

    # Check possible number of teams
    if math.comb(len(members), team_size) == 0:
        print("Not enough students to form a team")
        continue

    # 2. Generate possible teams
    teams = list(combinations(members, team_size))

    # 3. Randomly select one team
    selected_team = random.sample(teams, 1)[0]

    print("Selected Team:")

    for i, (name, marks) in enumerate(selected_team, 1):
        print(f"{i}. {name} - {marks}")

    # 4. Calculate total marks using reduce()
    total = reduce(lambda a, b: a + b[1], selected_team, 0)

    # 5. Calculate average marks
    average = total / len(selected_team)

    print("Total Marks:", total)
    print(f"Average Marks: {average:.2f}")