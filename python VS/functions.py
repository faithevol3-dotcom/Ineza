"""
A function is a reusable piece of code witha specific task.

Categories of functions:
1. Built in function
2. User defined function
3. Recursive function
4. Lambda function
5. Asyn Function
6. Higher order function
"""

#1. Built in fuctions
"""
These are function that are come with python after installation.
Examples:print(), sum(), len(), typeof(), float(), int()....
"""

student_marks = [98,87,98,90]
print(f"length of the list: {len(student_marks)}")

"""
Types of functions
1. Void functions
2. Returning functions
"""

##2. User defined functions
"""
These are custom made by the user to uniquely utilize in the program.

We use the 'def' key word to make these functions.

They can have parameters or can be made without parameters.

"""

# Examples
def greetings (name, course):
    print(f"Hi, {name}! ✌️\n welcome to {course}")

greetings("Ineza", "Structured Programming")

##3. Returning functions
"""
These use the return key word at the end to output results
"""

def addition(num1, num2, num3):
    summation =num1 + num2 +num3
    return summation

def subration(num1, num2, num3):
    differences =num1 - num2 -num3 
    return differences

def multiplication(num1, num2 , num3):
   product = num1 * num2 * num3
   return product

def division(num1, num2, num3):
    quotient = num1 / num2 / num3
    return quotient

def menu():
  while True:
    print("simple calc")
    print("1. addition\n")
    print("2. subration\n")
    print("3. multiplication\n")
    print("4. division\n")
    print("5. exist\n")

    choice =int(input("choose an operation:"))

    if choice ==5:
        print("Goodbye...")
        break
    num_1 = float(input("Enter first number:"))
    num_2 = float(input(" Enter second number"))
    num_3 = float(input("Enter third number:"))

    if choice ==1:
        print(addition(num_1, num_2, num_3))
    elif choice ==2:
        print(subration(num_1, num_2, num_3))
    elif choice ==3:
        print(multiplication(num_1, num_2, num_3))
    elif choice ==4:
        print(division(num_1, num_2, num_3))

    else:
        print("choose a number between 1-4")
    menu()

    print(addition(2, 78, 50))

