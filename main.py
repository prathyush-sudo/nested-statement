# This program checks if a student is allowed to attend an exam based on their attendance and medical cause.
medical_input = input("do you have a medical cause? (Y/N): ").strip().upper()
# If the student has a medical cause, they are allowed to attend the exam regardless of their attendance percentage.
if medical_input == "Y":
    print("You are allowed")
else:   
    Attendance = int(input("How many times have you attended? "))
    if Attendance >= 75:
        print("You are allowed")
    else:  print("You are not allowed")