
students = []


# Validate student names
def get_name(message):
    while True:
        name = input(message).strip()

        if name and all(
            part.isalpha() for part in name.split()
        ):
            return name

        print("Invalid name! Use letters only.")


# Get positive integer
def get_positive_integer(message):
    while True:
        try:
            number = int(input(message))

            if number > 0:
                return number

            print("Number must be greater than zero.")

        except ValueError:
            print("Please enter a valid integer.")


# Get valid grade
def get_grade():
    while True:
        try:
            grade = float(input("Grade (0-20): "))

            if 0 <= grade <= 20:
                return grade

            print("Grade must be between 0 and 20.")

        except ValueError:
            print("Please enter a valid number.")


print("=== Student Management System ===")

student_count = get_positive_integer(
    "Enter number of students: "
)


# Register students
for i in range(student_count):

    print("\nStudent number", i + 1)

    first_name = get_name("First name: ")
    last_name = get_name("Last name: ")

    courses = []

    course_count = get_positive_integer(
        "Number of courses: "
    )

    # Register courses
    for j in range(course_count):

        print("\nCourse number", j + 1)

        while True:
            course_name = input("Course name: ").strip()

            if course_name:
                break

            print("Course name cannot be empty.")

        units = get_positive_integer("Course units: ")
        grade = get_grade()

        courses.append({
            "name": course_name,
            "units": units,
            "grade": grade
        })

    # Calculate weighted average
    total_units = sum(
        course["units"] for course in courses
    )

    weighted_sum = sum(
        course["units"] * course["grade"]
        for course in courses
    )

    average = weighted_sum / total_units

    students.append({
        "first_name": first_name,
        "last_name": last_name,
        "courses": courses,
        "average": average
    })


# Display all students
print("\n========== Student Report ==========")

for student in students:

    print("\nFirst name:", student["first_name"])
    print("Last name:", student["last_name"])

    print("Courses:")

    for course in student["courses"]:
        print(
            "Course:", course["name"],
            "| Units:", course["units"],
            "| Grade:", course["grade"]
        )

    print("Average:", round(student["average"], 2))


# Sort students by average
sorted_students = sorted(
    students,
    key=lambda student: student["average"],
    reverse=True
)

print("\n========== Sorted Students ==========")

for student in sorted_students:
    full_name = (
        student["first_name"] + " " +
        student["last_name"]
    )

    print(
        full_name,
        "- Average:",
        round(student["average"], 2)
    )


# Find highest and lowest averages
averages = [
    student["average"] for student in students
]

highest_average = max(averages)
lowest_average = min(averages)

print("\n========== Highest Average ==========")

for student in students:
    if student["average"] == highest_average:
        print(
            student["first_name"],
            student["last_name"],
            "- Average:",
            round(highest_average, 2)
        )


print("\n========== Lowest Average ==========")

for student in students:
    if student["average"] == lowest_average:
        print(
            student["first_name"],
            student["last_name"],
            "- Average:",
            round(lowest_average, 2)
        )


# Conditional students
print("\n========== Conditional Students ==========")

conditional_students = [
    student for student in students
    if student["average"] < 12.0
]

if conditional_students:
    for student in conditional_students:
        print(
            student["first_name"],
            student["last_name"],
            "- Average:",
            round(student["average"], 2)
        )
else:
    print("No conditional students found.")


# Search by last name
print("\n========== Search Student ==========")

search_name = input(
    "Enter last name to search: "
).strip()

found_students = [
    student for student in students
    if student["last_name"].casefold()
    == search_name.casefold()
]

if found_students:
    for student in found_students:
        print(
            student["first_name"],
            student["last_name"],
            "- Average:",
            round(student["average"], 2)
        )
else:
    print("No students found with this last name.")


print("\nProgram finished.")
