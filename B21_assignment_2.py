#CLASS SN : B21
#GRADE SUMMARY & STUDENT CARD
def grade_summary(*args, subject="General"):
    if not args:
        return "No scores provided."

    highest = args[0]
    lowest = args[0]
    total = 0

    for score in args:
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score
        total += score

    count = len(args)
    average = round(total / count, 1)

    return (  
        f"Subject: {subject} | "
        f"Scores: {count} | "
        f"Highest: {highest} | "
        f"Lowest: {lowest} | "
        f"Average: {average}"
    )


# --- Tests ---
print("=== grade_summary Tests ===")
print(grade_summary(92, 85, 60, 78, 72, 70, subject="Mathematics"))
print(grade_summary(55, 90, 45, 88))                  
print(grade_summary(100, subject="Python Basics"))    
print(grade_summary())                                



# FUNCTION 2: student_card

def student_card(name, cohort, **kwargs):
    
    fields = {"Name": name, "Cohort": cohort}
    fields.update(kwargs)

    print()
    for label, value in fields.items():
        print(f"{label}: {value}")
    print()


print("=== student_card Tests ===")

student_card(
    "Ada Okafor", 3,
    track="Data Engeenering",
    level="Intermediate"
)

student_card(
    "Chukwuemeka Eze", 2,
    track="Backend Development",
    level="Advanced",
    email="emekae@gmail.com"
)

student_card("Bethel MIracle", 3)