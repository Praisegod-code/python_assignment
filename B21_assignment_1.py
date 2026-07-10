#CLASS SN : B21
#STUDENT SCORE ANALYZER

students = []
while True:
    name = input("Enter student name (or 'done' to finish): ").strip()

    if name == "done":
        break

    if name == "":
        print("Student name cannot be empty. Try again.")
        continue
    
    if name.isdigit():
        print("Invalid name. Names cannot be just numbers. Try again.")
        continue
    


    scores = []

    for i in range(1, 4):
        while True:
            raw = input(f"Enter score {i}: ").strip()

            if not raw.isdigit() and not (raw.lstrip('-').isdigit()):
                print("Invalid input. Please enter a number.")
                continue

            score = int(raw)

            if score < 0 or score > 100:
                print("Invalid score. Enter 0–100.")
            else:
                scores.append(score)
                break 
            
    student = {  
        "name": name,
        "scores": scores,
        "average": None,
        "grade": None,
        "status": None
    }

    students.append(student)
    print("Student added.")


if len(students) == 0:
    print("No students entered. Exiting.")
    exit()



# AVERAGE CALCULATION & GRADE ASSIGNMENT


for student in students:
    total = 0
    for score in student["scores"]:
        total += score

    average = round(total / 3, 1)
    student["average"] = average

    
    if average >= 50:
        student["status"] = "PASS"
    else:
        student["status"] = "FAIL"

    
    if average >= 80:
        student["grade"] = "A"
    elif average >= 65:
        student["grade"] = "B"
    elif average >= 50:
        student["grade"] = "C"
    elif average >= 40:
        student["grade"] = "D"
    else:
        student["grade"] = "F"



top_student = None
top_average = 0

for student in students:
    if student["average"] > top_average:
        top_average = student["average"]
        top_student = student


# FIND STUDENTS WITH SPECIAL SCORE CONDITIONS


failing_score_students = [] 
perfect_score_students = []  

for student in students:
    for score in student["scores"]:
        if score < 40:
            
            if student["name"] not in failing_score_students:
                failing_score_students.append(student["name"])

        if score == 100:
            if student["name"] not in perfect_score_students:
                perfect_score_students.append(student["name"])


# CALCULATE CLASS AVERAGE

total_averages = 0

for student in students:
    total_averages += student["average"]

class_average = round(total_averages / len(students), 1)


# GENERATE BACKEND REPORT


print("\n" + "=" * 40)
print("STUDENT PERFORMANCE REPORT")
print("=" * 40)

for index, student in enumerate(students, start=1):
    print(f"{index}. {student['name']}")
    print(f"   Scores: {student['scores']}")
    print(f"   Average: {student['average']}")
    print(f"   Grade: {student['grade']}")
    print(f"   Status: {student['status']}")

print("=" * 40)
print(f"Class Average: {class_average}")

if top_student:
    print(f"Top Performer: {top_student['name']} ({top_student['average']})")
else:
    print("Top Performer: None")


if failing_score_students:
    print(f"Students with failing scores: {', '.join(failing_score_students)}")
else:
    print("Students with failing scores: None")


if perfect_score_students:
    print(f"Students with perfect scores: {', '.join(perfect_score_students)}")
else:
    print("Students with perfect scores: None")

print("=" * 40)


# BONUS — SEARCH FEATURE


while True:
    search = input("\nEnter a student name to view details (or 'exit' to quit): ").strip()

    if search.lower() == "exit":
        print("Goodbye!")
        break

    found = False 

    for student in students:
        # Case-insensitive match using .lower()
        if student["name"].lower() == search.lower():
            print(f"\nName:    {student['name']}")
            print(f"Scores:  {student['scores']}")
            print(f"Average: {student['average']}")
            print(f"Grade:   {student['grade']}")
            print(f"Status:  {student['status']}")
            found = True
            break

    if not found:
        print("Student not found.")