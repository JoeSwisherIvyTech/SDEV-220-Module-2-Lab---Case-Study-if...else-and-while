# Joseph Swisher
# Module 2 Lab - Case Study: if...else and while
# This program takes an inputted student's name and GPA and tells the user if that student qualifies for the Honor Roll or Dean's List.

while True:
    last_name = input("What is the student's last name? (Input ZZZ to end the program): ")
    if last_name == "ZZZ":
        break
    first_name = input("What is the student's first name?: ")
    student_GPA = float(input("What is the student's GPA?: "))

    if student_GPA >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List!")
    elif student_GPA >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll!")
    else:
        print(f"{first_name} {last_name} didn't make the Dean's List or the Honor Roll. Better luck next time!")

    print("========================================================")