# Level 10
# 🐍 PYTHON CODING CHALLENGE
# 🟢 LEVEL 1 — EASY | TASKS 1–3
# 📚 Topics:
# 🔹 input() — User input
# 🔹 int() — Data conversion
# 🔹 for and while loops
# 🔹 if, elif, else — Conditions

# ━━━━━━━━━━━━━━━━━━━━━━

# 🧩 TASK 01 — AGE CHECKER
# ⭐ Difficulty: 1/5 | 🟢 EASY

# 📌 Your Mission:

# Create a program that asks the user to enter their age.

# Convert the entered age into an integer and determine their age category.

# 📋 Requirements:
# 👶 Under 13 → Print Child
# 🧑 Between 13 and 17 → Print Teenager
# 👨 18 or older → Print Adult

# 💻 Example:
# Enter your age: 16
# You are a Teenager!


# 🛠️ Concepts: input(), int(), if / elif / else

# ━━━━━━━━━━━━━━━━━━━━━━

# 🧩 TASK 02 — EVEN OR ODD?
# ⭐ Difficulty: 1/5 | 🟢 EASY

# 📌 Your Mission:

# Ask the user to enter a positive integer N.

# Use a for loop to check every number from 1 to N and determine whether it is even or odd.

# 📋 Requirements:
# 🔢 Ask the user for a positive integer.
# 🔁 Use a for loop.
# ✅ Print Even for even numbers.
# ❌ Print Odd for odd numbers.

# 💻 Example:
# Enter a number: 5

# 1 - Odd
# 2 - Even
# 3 - Odd
# 4 - Even
# 5 - Odd


# 🛠️ Concepts: input(), int(), for, if / else, %

# ━━━━━━━━━━━━━━━━━━━━━━

# 🧩 TASK 03 — PASSWORD SECURITY
# ⭐⭐ Difficulty: 2/5 | 🟢 EASY

# 📌 Your Mission:

# Create a password verification system.

# The correct password is python123.

# The program must keep asking for a password until the user enters the correct one.

# 📋 Requirements:
# 🔐 Ask the user to enter a password.
# 🔁 Use a while loop to repeat the question.
# ❌ Incorrect password → Print Try again!
# ✅ Correct password → Print Access granted!
# 🛑 Stop the loop when the password is correct.

# 💻 Example:
# Enter password: hello
# ❌ Try again!

# Enter password: 12345
# ❌ Try again!

# Enter password: python123
# ✅ Access granted!


# 🛠️ Concepts: input(), while, if / else, strings
# Additional Task:

# correct_password = "python123"
# input_password = ""

# while input_password != correct_password:
#     input_password = input("Please enter correct password: ")

#     if input_password == correct_password:
#         print("✅ Access granted!")
#     else:
#         print("❌ Try again!")


# თქვენი დავალებაა დაითალოთ რამდენჯერ შეეშალა მომხმარებელს პაროლი და თუ შეცდომების რაოდენობა გაუტოლდება 3 უნდა შეწყვიტოთ პროგრამა.
# 🟡 TASK 04 — STUDENT GRADE CALCULATOR
# ⭐⭐⭐ Difficulty: 3/5 | 🟡 MEDIUM

# 📌 Your Mission:

# Create a program that calculates student grades.

# First, ask the user how many students are in the classroom.

# Then use a for loop to ask for each student's score.

# 📋 Requirements:
# 🔢 Ask how many students there are.
# 🔁 Use a for loop to enter each student's score.
# 📊 Convert each score into a grade.
# ❌ Scores must be between 0 and 100.
# ✅ Count how many students passed (60 or higher).
# 📢 Display the total number of students who passed and failed.

# 🎓 Grading System:
# 90–100 → A
# 80–89  → B
# 70–79  → C
# 60–69  → D
# 0–59   → F


# 💻 Example:
# How many students? 3

# Student 1 score: 95
# Grade: A

# Student 2 score: 72
# Grade: C

# Student 3 score: 45
# Grade: F

# Total passed: 2
# Total failed: 1


# 🛠️ Concepts: input(), int(), for, if / elif / else, counters
# 🟡 TASK 05 — ATM WITHDRAWAL SYSTEM
# ⭐⭐⭐ Difficulty: 3/5 | 🟡 MEDIUM

# 📌 Your Mission:

# Create a simple ATM simulator that allows users to withdraw money from their bank account.

# 💰 Starting Balance: 500 GEL

# 📋 Requirements:
# 🔁 Use a while loop to keep asking for withdrawal amounts.
# 💵 Convert the entered amount into a float.
# ❌ If the amount is greater than the balance, print Insufficient funds!
# ⚠️ If the amount is negative, print Invalid amount!
# 🛑 If the amount is zero, stop the program.
# ✅ Otherwise, subtract the amount from the balance.
# 📊 Display the remaining balance after each successful withdrawal.

# 💻 Example:
# ====== ATM SYSTEM ======
# Current Balance: 500 GEL

# Enter withdrawal amount: 100
# Withdrawal successful!
# Remaining Balance: 400 GEL

# Enter withdrawal amount: 450
# Insufficient funds!

# Enter withdrawal amount: -20
# Invalid amount!

# Enter withdrawal amount: 150
# Withdrawal successful!
# Remaining Balance: 250 GEL

# Enter withdrawal amount: 0
# ATM session ended.


# 🛠️ Concepts: input(), float(), while, if / elif / else, arithmetic

#? TASK 1

# age = int(input("Enter your age: "))

# if age < 13:
#     print("You are a Child!")
# elif age <= 17:
#     print("You are a Teenager!")
# else:
#     print("You are an Adult!")

# #? TASK 2

# n = int(input("Enter a number: "))

# for i in range(1, n + 1):
#     if i % 2 == 0:
#         print(f"{i} - Even")
#     else:
#         print(f"{i} - Odd")

# #? TASK 3

# correct_password = "python123"
# input_password = ""

# while input_password != correct_password:
#     input_password = input("Enter password: ")

#     if input_password == correct_password:
#         print("✅ Access granted!")
#     else:
#         print("❌ Try again!")

#? TASK 4
# students = int(input('რამდენი სტუდენტი არის კლასში: '))
# passed = 0
# failed = 0
# for i in range(1,students+1):
#     score = int(input(f'რა ქულა მიიღო {i} სტუდენტმა'))
#     if score < 0 or score > 100:
#         print('არასწორი მონაცემი გაქვს შემოყვანილი')

#     elif score >= 90:
#         print(f'Student {i} score: {score}')
#         print('Grade: A')
#         passed+=1

#     elif score >= 80:
#         print(f'Student {i} score: {score}')
#         print('Grade: B')
#         passed+=1

#     elif score >= 70:
#         print(f'Student {i} score: {score}')
#         print('Grade: C')
#         passed+=1

#     elif score >= 60:
#         print(f'Student {i} score: {score}')
#         print('Grade: D')
#         passed+=1

#     elif score >= 0:
#         print(f'Student {i} score: {score}')
#         print('Grade: F')
#         failed+=1

# print(f'Total passed: {passed}')
# print(f'Total failed: {failed}')
#? TASK 5

DoneNum = 1
DepositNum = 5
Balance = 500
print('====== ATM SYSTEM ======')
print('💰 | BALANCE -',Balance,'💵')
chosse = input('what you want get or put: ')
if chosse == 'get':
    while True:
        withdraw = float(input('🔁 | Enter withdrawal amount - '))
        if withdraw > Balance:
            print('❌ | There is not enough money!')

            chosse2 = input("what you wan't get out or stay (out/stay)")
            if chosse2 == 'stay':
                continue
            else:
                break

        else:
            Balance -= withdraw
            print('✅ | Withdrawal successful!')
            print('📋 | Remaining Balance',Balance,'💵')
            chosse2 = input("what you wan't get out or stay (out/stay)")

            if chosse2 == 'stay':
                continue
            else:
                break

elif chosse == 'put':
    while True:
        put = int(input('enter how much you want to put: '))
        Balance+=put
        print('✅ | put successful!')
        print('📋 | Remaining Balance',Balance,'💵')

        chosse2 = input("what you wan't get out or stay (out/stay)")
        if chosse2 == 'stay':
            continue
        else:
            break