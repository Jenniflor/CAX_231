#This script calculates the average grade for each course in a dictionary of courses and their corresponding grades.
def get_average_grde(grades_tuple):
    total = sum(grades_tuple)# Calculate the total of the grades by summing the values in the tuple
    average = total / len(grades_tuple) # Calculate the average grade
    return average
course_grades={"Math": (85, 90, 78, 92), "Science": (88, 85, 90, 87), "History": (90, 92, 88, 85), "English": (72, 78, 85, 97), "Art": (95, 90, 92, 88)}
for course, grades in course_grades.items():
    average_grade = get_average_grde(grades)
    print(f"The average grade for {course} is: {average_grade:.2f}")