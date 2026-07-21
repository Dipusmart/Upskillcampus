import csv
import os

FILE_NAME = "students.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll No", "Name", "Age", "Course"])


def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, age, course])

    print("Student Added Successfully!\n")


def display_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        print("\n----- Student Records -----")
        for row in reader:
            print("{:<10} {:<20} {:<10} {:<15}".format(*row))
    print()


def search_student():
    roll = input("Enter Roll No to Search: ")

    found = False
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) > 0 and row[0] == roll:
                print("\nStudent Found")
                print("Roll No :", row[0])
                print("Name    :", row[1])
                print("Age     :", row[2])
                print("Course  :", row[3])
                found = True
                break

    if not found:
        print("Student Not Found!\n")


def update_student():
    roll = input("Enter Roll No to Update: ")
    rows = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) > 0 and row[0] == roll:
                print("Enter New Details")
                row = [
                    roll,
                    input("Name: "),
                    input("Age: "),
                    input("Course: ")
                ]
                found = True
            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("Student Updated Successfully!\n")
    else:
        print("Student Not Found!\n")


def delete_student():
    roll = input("Enter Roll No to Delete: ")
    rows = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) > 0 and row[0] != roll:
                rows.append(row)
            else:
                found = True

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("Student Deleted Successfully!\n")
    else:
        print("Student Not Found!\n")


while True:
    print("========== Student Management System ==========")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!\n")