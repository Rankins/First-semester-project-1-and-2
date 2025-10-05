# -*- coding: utf-8 -*-
"""
Created on Sun Oct  5 09:02:26 2025

@author: dukem
"""

# main.py

from student_data import add_student, view_students, get_average_grade

def menu():
    while True:
        print(" Student Management System ")
        print("1. Add Student")
        print("2. View Students")
        print("3. Get Average Grade")
        print("4. Exit")

        choice = int(input("Select an option (1–4): "))

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            get_average_grade()
        elif choice == "4":
            print(" Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()