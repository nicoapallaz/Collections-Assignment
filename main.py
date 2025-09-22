def gradetopercentage(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 70:
        return "C"
    elif grade >= 60:
        return "D"
    else:
        return "F"

name = input("What is your name? ")
grade1 = int(input("Input a grade. "))
grade2 = int(input("Input a grade. "))
grade3 = int(input("Input a grade. "))
grade4 = int(input("Input a grade. "))
grade5 = int(input("Input a grade. "))
grades = [grade1, grade2, grade3, grade4, grade5]
average = (grade1 + grade2 + grade3 + grade4 + grade5) / len(grades)
print(name)
print(average)
print("Letter Grade:")
print(gradetopercentage(average))