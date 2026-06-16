# Student-Report-Card
#This program can used for help teacher they can score student and see which grade they got and who is the topper

n = int(input("Enter number of students: "))#like how many students you want 

students = []#it will store students name 
percentages = []#it will store students percentage 

for i in range(n):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    eng = int(input("Enter English marks: "))#it takes the students English marks
    maths = int(input("Enter Maths marks: "))#it takes the students Maths marks
    phy = int(input("Enter Physics marks: "))#it takes the students phy marks

    percentage = (eng + maths + phy) / 3#it will store the students percentage 

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    students.append(name)
    percentages.append(percentage)

    print("Percentage =", percentage)
    print("Grade =", grade)

    file = open("report.txt", "a")

    file.write("Name : " + name + "\n")
    file.write("Percentage : " + str(percentage) + "\n")
    file.write("Grade : " + grade + "\n")
    file.write("---------------------\n")

    file.close()

highest = max(percentages)

index = percentages.index(highest)

print("\n===== RESULT SUMMARY =====")

print("Topper =", students[index])

print("Highest Percentage =", highest)

print("\nData saved in report.txt")
