months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")  
try:
    months[0] = "NewMonth"  # This will raise an error since tuples
except TypeError as e:
    print(f"Tuples are immutable, error: {e}")
print(months[0])
print(months[1:4])
studentsGrades ={"John": 85,
                "Mary": 92,
                 "Bob": 78,
                 "Alice": 90}
#Dictonary input from user to add a new student and their grade to the existing dictionary
newStudent = input("Enter a new student name: ")
newGrade = int(input(f"Enter {newStudent}'s grade: "))
studentsGrades[newStudent] = newGrade #this part adds the new student and their grade to the existing dictionary
print("Updated student grades:", studentsGrades)
for student, grade in studentsGrades.items():
    print(f"{student}: {grade}")