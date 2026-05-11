# =========================
# 1. Manual Trace Answers
# =========================

# a) 5 5 7
# b) 9 -5 9
# c) 8 12 12
# d) 13 13 13
# e) 5 5 17
# f) 17 15 17


# =========================
# 2. Manual Trace Answers
# =========================

# a) 3 5 3
# b) -2 -2 9
# c) 15 15 12
# d) 15 15 13
# e) 3 5 3
# f) 25 25 17


# =========================
# 3. Manual Trace Answers
# =========================

# a) 5 5 7
# b) -5 -5 9
# c) 8 15 8
# d) 13 15 13
# e) 5 5 17
# f) 25 25 17


# =========================
# 4. Student Resource Portal
# =========================

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "ad123":
    print("Access Granted: Faculty Dashboard")

elif username == "student" and password == "st2026":
    print("Access Granted: Notes and Practice Questions")

else:
    print("Invalid Credentials. Please try again.")


# =========================
# 5. Customer Final Bill
# =========================

total_purchase = float(input("Enter total purchase amount: "))

if total_purchase > 5000:

    member = input("Do you have membership card? (yes/no): ")

    if member.lower() == "yes":

        discount = total_purchase * 0.30
        final_bill = total_purchase - discount

        print("Discount =", discount)
        print("Final Bill =", final_bill)

    else:

        print("No discount")
        print("Final Bill =", total_purchase)

else:

    print("No discount")
    print("Final Bill =", total_purchase)


# =========================
# 6. Magic Forest Adventure
# =========================

print("Welcome to the Magic Forest")

choice1 = input("Go North or South? ").lower()

if choice1 == "north":

    choice2 = input("Cross the river? (yes/no): ").lower()

    if choice2 == "yes":

        print("Cross the river. End")

    else:

        choice3 = input("Choose Fairy, Ogre, or Elf: ").lower()

        if choice3 == "elf":

            print("YOU WIN")

        else:

            print("GAME OVER")

else:

    print("GAME OVER")


# =========================
# 7. Traffic Light System
# =========================

light = input("Enter traffic light color: ").lower()

if light == "red":

    print("STOP")

elif light == "yellow":

    print("GET READY")

elif light == "green":

    print("GO")

else:

    print("Invalid traffic light color")


# =========================
# 8. Match Statement
# =========================

num = int(input("Enter number (1-4): "))

match num:

    case 1:
        print("Spring")

    case 2:
        print("Summer")

    case 3:
        print("Autumn")

    case 4:
        print("Winter")

    case _:
        print("Unknown")


# =========================
# 9. Bank Loan Approval
# =========================

age = int(input("Enter age: "))
income = float(input("Enter monthly income: "))
credit_score = int(input("Enter credit score: "))

if 21 <= age <= 60:

    if income >= 30000:

        if credit_score >= 700:

            print("Loan Approved")

        else:

            print("Credit score too low")

    else:

        print("Income too low")

else:

    print("Invalid age")


# =========================
# 10. BMI Calculator
# =========================

weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meter: "))

bmi = weight / (height * height)

if bmi < 18.5:

    status = "Underweight"

elif bmi <= 25:

    status = "Normal weight"

elif bmi <= 30:

    status = "Overweight"

else:

    status = "Obese"

print("BMI =", round(bmi, 1))
print("Status =", status)


# =========================
# 11. Movie Ticket Booking
# =========================

age = int(input("Enter age: "))
member = input("Membership card? (yes/no): ").lower()

if age < 12:

    ticket = 0

elif 12 <= age <= 60:

    if member == "yes":

        ticket = 150

    else:

        ticket = 200

else:

    ticket = 100

print("Ticket Price = Rs.", ticket)


# =========================
# 12. Employee Bonus
# =========================

salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:

    bonus = salary * 0.05

else:

    bonus = 0

print("Bonus Amount =", bonus)


# =========================
# 13. Area of Circle
# =========================

radius = float(input("Enter radius: "))

area = 3.14 * radius * radius

print("Area of circle =", area)


# =========================
# 14. Wage Calculator
# =========================

age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days: "))

wage = 0

if 18 <= age < 30:

    if gender == "M":

        wage = 700

    elif gender == "F":

        wage = 750

elif 30 <= age <= 40:

    if gender == "M":

        wage = 800

    elif gender == "F":

        wage = 850

else:

    print("Invalid age")

if wage != 0:

    total = wage * days

    print("Total Wage =", total)


# =========================
# 15. Fizz Buzz
# =========================

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:

    print("Fizz Buzz")

elif num % 3 == 0:

    print("Fizz")

elif num % 5 == 0:

    print("Buzz")

else:

    print(num)


# =========================
# 16. Electricity Bill
# =========================

usage = int(input("Enter electricity usage: "))

if usage < 100:

    bill = usage * 5

elif usage <= 300:

    bill = (100 * 5) + ((usage - 100) * 8)

else:

    bill = (100 * 5) + (200 * 8) + ((usage - 300) * 10)

print("Electricity Bill = Rs.", bill)


# =========================
# 17. Rock Paper Scissors
# =========================

player1 = input("Player 1: ").lower()
player2 = input("Player 2: ").lower()

if player1 == player2:

    print("Tie")

elif (player1 == "rock" and player2 == "scissors") or \
     (player1 == "paper" and player2 == "rock") or \
     (player1 == "scissors" and player2 == "paper"):

    print("Player 1 Wins")

else:

    print("Player 2 Wins")


# =========================
# 18. Positive Even/Odd
# =========================

num = int(input("Enter a number: "))

if num > 0:

    if num % 2 == 0:

        print("Positive Even")

    else:

        print("Positive Odd")

else:

    print("Number is not positive")


# =========================
# 19. Store Discount
# =========================

total_amount = float(input("Enter total amount: "))
is_member = input("Are you a member? (yes/no): ").lower()

if total_amount > 1000 and is_member == "yes":

    discount = total_amount * 0.20

elif total_amount > 1000 and is_member == "no":

    discount = total_amount * 0.10

else:

    discount = 0

final_amount = total_amount - discount

print("Discount =", discount)
print("Final Amount =", final_amount)


# =========================
# 20. Planet Weight Converter
# =========================

earth_weight = float(input("Enter Earth weight: "))
planet = int(input("Enter planet number (1-7): "))

if planet == 1:

    result = earth_weight * 0.38
    print("Weight on Mercury =", result)

elif planet == 2:

    result = earth_weight * 0.91
    print("Weight on Venus =", result)

elif planet == 3:

    result = earth_weight * 0.38
    print("Weight on Mars =", result)

elif planet == 4:

    result = earth_weight * 2.53
    print("Weight on Jupiter =", result)

elif planet == 5:

    result = earth_weight * 1.07
    print("Weight on Saturn =", result)

elif planet == 6:

    result = earth_weight * 0.89
    print("Weight on Uranus =", result)

elif planet == 7:

    result = earth_weight * 1.14
    print("Weight on Neptune =", result)

else:

    print("Invalid planet number")


# =========================
# 21. Marks Percentage
# =========================

m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))

total = m1 + m2 + m3 + m4
percentage = total / 4

print("Total =", total)
print("Percentage =", percentage)

if percentage > 70:

    print("Distinction")

elif percentage > 60:

    print("First")

elif percentage > 40:

    print("Pass")

else:

    print("Fail")


# =========================
# 22. ATM Simulation
# =========================

is_valid = True
balance = 5000
correct_pin = 123

if is_valid:

    pin = int(input("Enter PIN: "))

    if pin == correct_pin:

        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:

            amount = float(input("Enter amount: "))

            if amount <= balance:

                balance = balance - amount
                print("Remaining Balance =", balance)

            else:

                print("Insufficient Balance")

        elif choice == 2:

            print("Current Balance =", balance)

        elif choice == 3:

            print("Thank you for visiting")

        else:

            print("Invalid option")

    else:

        print("Wrong PIN")

else:

    print("Invalid card")

