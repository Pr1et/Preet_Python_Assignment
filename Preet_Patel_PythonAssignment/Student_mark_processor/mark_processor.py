import numpy as np

# To read the input file
def read_student_file(filename):
    students = []

    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                try:
                    reg, exam, cw = line.split(",")
                    reg = reg.strip()
                    exam = float(exam.strip())
                    cw = float(cw.strip())

                    students.append((reg, exam, cw))

                except ValueError:
                    print(f"Skipping invalid line: {line}")

        return students

    except FileNotFoundError:
        print("Error: Input file not found.")
        return []

    except Exception as e:
        print("Unexpected error while reading file:", e)
        return []


# To calculate the overall marks
def compute_overall(exam, cw):
    return exam * 0.6 + cw * 0.4

# To assign the rules for grade system
def assign_grade(mark):
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"


# To create the numpy array
def create_numpy_array(data):
    dtype = [
        ("reg_no", "U10"),
        ("exam", float),
        ("coursework", float),
        ("overall", float),
        ("grade", "U2")
    ]

    arr = np.zeros(len(data), dtype=dtype)

    for i, (reg, ex, cw) in enumerate(data):
        overall = compute_overall(ex, cw)
        grade = assign_grade(overall)
        arr[i] = (reg, ex, cw, overall, grade)

    return arr


# Sorting the overall marks
def sort_by_overall(arr):
    return np.sort(arr, order="overall")[::-1]


# To write the result to the output file
def write_output(filename, arr):
    try:
        with open(filename, "w") as f:
            f.write("RegNo, Exam, Coursework, Overall, Grade\n")
            for row in arr:
                f.write(f"{row['reg_no']}, {row['exam']}, {row['coursework']}, "
                        f"{row['overall']:.2f}, {row['grade']}\n")

        print(f"Output written successfully to {filename}")

    except Exception as e:
        print("Error writing output file:", e)


# This function is used to display grade statistics
def grade_statistics(arr):
    grades, counts = np.unique(arr["grade"], return_counts=True)
    print("\nGRADE STATISTICS:")
    for g, c in zip(grades, counts):
        print(f"Grade {g}: {c} students")


# main program to run the output
input_file = "students.txt"
output_file = "students_output_results.txt"

students = read_student_file(input_file)

if students:
    arr = create_numpy_array(students)
    arr_sorted = sort_by_overall(arr)

    print("\nSORTED STUDENT RESULTS:")
    print(arr_sorted)

    write_output(output_file, arr_sorted)
    grade_statistics(arr_sorted)
else:
    print("No valid data to process.")
