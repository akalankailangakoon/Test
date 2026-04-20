name = input("Enter student name: ")
course = input("Enter student's course: ")

total_classes = int(input("Enter total classes held: "))
classes_attended = int(input("Enter classes attended: "))

if total_classes <= 0:
     print("Total classes must be greater than 0.")
else:
    attendance_percentage = (classes_attended / total_classes) * 100

    print("Student Name:", name)
    print("Course:", course)
    print("Attendance Percentage:", round(attendance_percentage, 2), "%")

    if attendance_percentage >= 75:
       print("Status: Allowed for exam")
    else:
      print("Status: Not allowed for exam")

