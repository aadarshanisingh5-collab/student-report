print("Student Report Card Management")
students = [] #list that contains nothing
n = int(input("Enter number of students:"))

for i in range(n): #loop condition in python
    name = input("Enter student name:")
    parent = input("Enter name of the parent:")
    roll = int(input("Enter roll number of student:"))
    attendance = int(input("Enter attendance:"))
    maths = int(input("Enter maths marks:"))
    physics = int(input("Enter physics marks:"))
    english = int(input("Enter english marks"))



student_data = { #dictionary in c
    "name" : name,
    "parent" : parent,
    "roll" : roll,
    "attendance" : attendance,
    "maths" : maths,
    "physics" : physics,
    "english" : english
    
}
students.append(student_data) #this helps to add student dictionary to the list student

for s in students:
    total = s["maths"] + s["physics"] + s["english"]
      #formula for percentage and total marks
    percentage = (total / 300) * 100

if percentage >= 30:
 result = "pass"
else : 
 result = "fail"
s["total"] = total
s["percentage"] = percentage
s["result"] = result

print("\nStudent:", s["name"])
print("Total:", total)
print("Percentage:", percentage, "%")
print("Result:", result)