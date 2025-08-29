# Student Record Management System
# This program allows adding, displaying, and searching student records.
# Each student record includes name, roll number, and marks in three subjects.
# The records are stored in a text file named "students.txt".
# The program provides a menu-driven interface for user interaction.


#---------------------------START OF PROGRAM---------------------------#
#----------------Function to add a new student record------------------#

def add_student():
    with open("students.txt", "a") as file:
        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")
        marks_sub_1 = input("Enter marks for subject 1: ")  
        marks_sub_2 = input("Enter marks for subject 2: ")
        marks_sub_3 = input("Enter marks for subject 3: ")
        file.write(f"{name},{roll_no},{marks_sub_1},{marks_sub_2},{marks_sub_3}\n")        
    print("Student added successfully.")

#-----------------------------------------------------------------------#    
#--------------Function to display all student records------------------#

def display_students():
    with open("students.txt", "r") as file:
        students = file.readlines()
        if not students:
            print("No student records found.")
            return
        for student in students:
            name, roll_no, marks_sub_1, marks_sub_2, marks_sub_3 = student.strip().split(",")
            avg = (int(marks_sub_1) + int(marks_sub_2) + int(marks_sub_3)) / 3
            if avg >= 90:
                grade = 'A'
            elif avg >= 80:
                grade = 'B'
            elif avg >= 70:
                grade = 'C'
            elif avg >= 60:
                grade = 'D'
            else:
                grade = 'Fail'
            print(f"Name: {name}, Roll No: {roll_no}, Marks: [{marks_sub_1}, {marks_sub_2}, {marks_sub_3}], Average: {avg:.2f}, Grade: {grade}")

#-----------------------------------------------------------------------#
#-----------Function to search for a student by roll number-------------#            

def search_student(roll_no):
    with open("students.txt", "r") as file:
        students = file.readlines()
        for student in students:
            name, r_no, marks_sub_1, marks_sub_2, marks_sub_3 = student.strip().split(",")
            if r_no == roll_no:
                print(f"Name: {name}, Roll No: {r_no}, Marks: [{marks_sub_1}, {marks_sub_2}, {marks_sub_3}]")
                return
        print("Student not found.")        

#-----------------------------------------------------------------------#
#-------------------Function for displaying the menu--------------------#

def menu():
        print("\nMenu:")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Exit")

#-----------------------------------------------------------------------#
#-------------------Main function to run the program--------------------#

def main():
    while True:
        menu()
        choice = input("Enter Your Choice (1-4): ")
        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            search_student(input("Enter roll number to search: "))
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
            
#-----------------------------------------------------------------------#
#-------------------Program execution starts here-----------------------#

if __name__ == "__main__":
    main()         
    
#----------------------------END OF PROGRAM----------------------------#
#----------------------------------------------------------------------#    