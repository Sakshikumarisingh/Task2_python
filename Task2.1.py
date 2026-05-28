#Conditional Statements

#Subtasl 1 . If else program
#1. This program checks if a number is positive, negative and zero
num = int(input("Enter number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


#2. This program checks if a number is even or odd
num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Voting eligibility
age = int(input("Enter age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")



#Subtask 2: Implement Nested if esle conditions\

#This program checks if a student is eligible for admission bassed on age and marks
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))

if age >= 17:
    if marks >= 75:
        print("Eligible for admission")
    else:
        print("Marks too low")
else:
    print("Age not eligible")


#ATM withdrawal validation
balance = 5000
withdraw = int(input("Enter amount: "))

if withdraw <= balance:
    if withdraw % 100 == 0:
        print("Withdrawal successful")
    else:
        print("Enter multiple of 100")
else:
    print("Insufficient balance")


#Employee bonus calculation
salary = int(input("Enter salary: "))
experience = int(input("Enter years of experience: "))

if salary >= 20000:
    if experience >= 2:
        print("Eligible for Bonus")
    else:
        print("Not eligible (less experience)")
else:
    print("Not eligible (low salary)")


#Subtask 3:Multiple conditions checking decision chains
#Student grade classification
marks = int(input("Enter marks: "))

if marks >= 90:
    print("A+")
elif marks >= 75:
    print("A")
elif marks >= 60:
    print("B")
else:
    print("C")

#Traffic signal simulation
light = input("Enter color: ")

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Wait")
elif light == "green":
    print("Go")
else:
    print("Invalid color")


#Weather recommendation system
temp = int(input("Enter temperature: "))

if temp > 30:
    print("Hot day")
elif temp >= 20:
    print("Pleasant weather")
else:
    print("Cold weather")



#Subtask 4: Handle multiple conditions

#Login validation
user = input("Username: ")
pwd = input("Password: ")

if user == "admin" and pwd == "1234":
    print("Login Successful")
else:
    print("Login Failed")


#Loan eligibility checker
age = int(input("Enter age: "))
income = int(input("Enter income: "))

if age >= 21 and income >= 25000:
    print("Loan Approved")
else:
    print("Loan Rejected")


#Scholarship eligibility system
marks = int(input("Enter marks: "))
attendance = int(input("Enter attendance %: "))

if marks >= 85 or attendance >= 90:
    print("Scholarship Granted")
else:
    print("Not Eligible")