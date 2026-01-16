from constraint import Problem, AllDifferentConstraint

problem = Problem()
courses = ["AI", "Web", "Systems", "Math"]
times = ["Mon 9", "Mon 11", "Tue 9", "Tue 11"]
for course in courses:
    problem.addVariable(course, times)
# Constraint 1: No two courses at same time
problem.addConstraint(AllDifferentConstraint(), courses)
# Constraint 2: AI and Math not on same day
def ai_math_constraint(ai, math):
    return ai.split()[0] != math.split()[0]
problem.addConstraint(ai_math_constraint, ["AI", "Math"])
# Constraint 3: Systems must be morning (9)
def systems_morning(time):
    return time.endswith("9")
problem.addConstraint(systems_morning, ["Systems"])
# Constraint 4: Web cannot be Monday
def web_not_monday(time):
    return not time.startswith("Mon")
problem.addConstraint(web_not_monday, ["Web"])
solutions = problem.getSolutions()
print(f"Total valid schedules found: {len(solutions)}\n")
def print_table(solution, index):
    print(f"Schedule #{index}")
    print("-" * 25)
    print(f"{'Course':<10} | Time")
    print("-" * 25)
    for course in courses:
        print(f"{course:<10} | {solution[course]}")
    print("-" * 25)
    print()
for i, sol in enumerate(solutions, start=1):
    print_table(sol, i)