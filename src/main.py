percentage = float(input("Enter academic percentage: "))
income = float(input("Enter family annual income: "))
attendance = float(input("Enter attendance percentage: "))
backlogs = int(input("Enter backlog count: "))

if percentage < 60:
    print("Not eligible for scholarship")

else:

    if percentage >= 90:
        scholarship = 100

    elif percentage >= 80:
        scholarship = 75

    elif percentage >= 70:
        scholarship = 50

    else:
        scholarship = 25

    print("Academic scholarship:", scholarship, "%")

    if income < 300000:

        if attendance >= 85:

            if backlogs == 0:
                print("Scholarship approved")
                print("Scholarship percentage:", scholarship, "%")

            else:
                print("Not eligible: Backlogs exist")

        else:
            print("Not eligible: Attendance below 85%")

    else:
        print("Not eligible: Family income exceeds limit")


print()
