student_marks={
    "alice" : 85,
    "bob" : 75,
    "carol" : 80,
    "david" : 70,
    "charlie" : 92,
    "diana": 88,
}
s_name=input("Enter student's name:")
if s_name in student_marks:
    print(f"The average marks of {s_name} is",student_marks[s_name])
else:
        print("no student with such name exist")