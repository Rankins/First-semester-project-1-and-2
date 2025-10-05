# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 11:51:50 2025

@author: dukem
"""

#%%


students = {
        id:{ 
            "name": "John Doe",
            "age": "15",
            "grade": "100"
        }
}

#%%
import random

def add_student():
      
    name = str(input("Enter student name: "))
    age = int(input("Enter student age: "))
    grade = float(input("Enter student grade: "))
        
    students.update({
        random.randint(100, 999): {
            "name" : name,
            "age" : age,
            "grade" : grade
        }
    }
    )
    print(f"{name} added successfully.")
    
#%%

def view_students():
    print("Student List:")
    for student_id in students:
        name = students[student_id].get("name")
        age = students[student_id].get("age")
        grade = students[student_id].get("grade")
    print(f"ID: {student_id} | Name: {name} | Age: {age} | Grade: {grade}")
    
#%%  
def get_average_grade():
    total = sum(student["grade"] for student in students)
    average = total / len(students)
    print(f"Average Grade: {average:.2f}")
    
