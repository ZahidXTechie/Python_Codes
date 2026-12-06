marks = float(input("Enter your marks: "))


def check_marks(marks):
    if marks >= 90:
        return "A grade"
    elif marks >= 80:
        return "B grade"
    elif marks >= 70:
        return "C grade"
    else:
        return "D grade"

result = check_marks(marks)
print("Your grade is: ", result)
if marks>=90:
    print("You have performed well !!! ", marks)
elif marks >= 80:
    print("Keep it up its Good ", marks)
elif marks >= 70:
    print("Alright its Ok but you can go better", marks)

else:
    print("You need to work hard ", marks)