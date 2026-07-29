students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]

def bubble_sort_gpa_desc(student_list):
    n = len(student_list)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if student_list[j]["gpa"] < student_list[j + 1]["gpa"]:
                student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]
                swapped = True
        if not swapped:
            break

bubble_sort_gpa_desc(students)

print("BẢNG XẾP HẠNG SINH VIÊN")
print("(BUBBLE SORT - GPA GIẢM DẦN)\n")

for rank, student in enumerate(students, 1):
    print(f"Top {rank}: {student['name']} - {student['gpa']} điểm")