#Task 2.3: Practice Coding

#Project 1:Grade calculator based on marks
marks = int(input("Enter Marks: "))

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)



#Project 2:
c = float(input("Enter Temperature: "))

f = (c * 9/5) + 32

print("Temperature in Fahrenheit:", f, "°F")



#Project 3:
username = "admin"
password = "1234"

u = input("Username: ")
p = input("Password: ")

if u == username and p == password:
    print("\nLogin Successful")
else:
    print("\nLogin Failed")



#Project 4:
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

num = int(input("Enter Number: "))

result = factorial(num)

print("Factorial:", result)