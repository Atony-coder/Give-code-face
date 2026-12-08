# Get the student's name, then each course name and the score for that course from the user
student = input("Student Name: ") 
course1 = input("Enter the first course name: ")
score1  = float(input("Enter the score for " + course1 + ": "))
course2 = input("Enter the second course name: ")
score2 = float(input("Enter the score for " + course2 + ": "))
course3 = input("Enter the third course name: ")
score3 = float(input("Enter the score for " + course3 + ": "))
# Work out the letter grade for each course score
# A: 80-100, B: 70-79, C: 60-69, D: 50-59, F: below 50
if 80 <= score1 <= 100:
    grade1 = "A"
elif 70 <= score1 < 80:
    grade1 = "B"
elif 60 <= score1 < 70:
    grade1 = "C"
elif 50 <= score1 <60:
    grade1 = "D"
else:
    grade1 = "F"
#  Provide the letter grades for course 2
if 80 <= score2 <= 100:
    grade2 = "A"
elif 70 <= score2 < 80:
    grade2 = "B"
elif 60 <= score2 < 70:
    grade2 = "C"
elif 50 <= score2 < 60:
    grade2 = "D"
else:
    grade2 = "F"
 #  Provide the letter grades for course 3
if 80 <= score3 <= 100:
    grade3 = "A"
elif 70 <= score3 < 80:
    grade3 = "B"
elif 60 <= score3 < 70:
    grade3 = "C"
elif 50 <= score3 < 60:
    grade3 = "D"
else:
    grade3 = "F"
#Calculates the average of the three scores
Average: float = (score1 + score2 + score3) / 3
# Input checking: if any score is below 0 or above 100, it shows an error
# Otherwise it works out the verdict and prints the results
if score1 < 0 or score1 > 100 or score2 < 0 or score2 > 100 or score3 < 0 or score3 > 100:
    print("Invalid score. Enter a value between 0 and 100.")
else:
    # Provides the overall verdict, Pass if the average is 50 or above, otherwise Fail
    if Average >= 50:
        verdict = "Pass"
    else:
        verdict = "Fail"
    # Prints the results
    print("Student:", student)
    print(course1 + ":", grade1, "-", "Pass" if score1 >= 50 else "Fail")
    print(course2 + ":", grade2, "-", "Pass" if score2 >= 50 else "Fail")
    print(course3 + ":", grade3, "-", "Pass" if score3 >= 50 else "Fail")
    print("Average:", Average)
    print("Verdict:", verdict)

