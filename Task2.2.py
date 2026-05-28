#Task 2.2:Reusable Functions

#Subtask 1:Define functions with parameters
def greet(name):
    print("Hello", name)

greet("Mukesh")
greet("Sakshi")


#Subtask 2:Return values from functions
def add(a, b):
    return a + b

result = add(10, 20)
print("Sum is:", result)

#Subtask 3:Use default Parameters
def greet(name="Guest"):
    print("Welcome", name)

greet()
greet("siya")


#Subtask 4:Understand Function Scope
x = 100   # global variable

def demo():
    y = 50   # local variable
    print("Global x:", x)
    print("Local y:", y)

demo()