""" 
1. take nu1 and num2
2. take an input asking the user what operation to perform
3. check if the selected option exists and carry out the arithemetic opertion
"""

print("Welcome to codesignatured's calculator!!!")

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter second number: "))

print("select and option below:\nA)Addition\nB)Subtraction\nC)Multiplication\nD)Division")

operation_input = input("==> ").lower()

if operation_input == "a":
    print(f"the sum of {num1} and {num2} is {num1 + num2}")
elif operation_input == "b":
    print(f"the difference of {num1} and {num2} is {num1 - num2}")
elif operation_input == "c":
    print(f"the quotient of {num1} and {num2} is {num1 / num2}")
elif operation_input == "d":
    print(f"the product of {num1} and {num2} is {num1 * num2}")
else:
    print(f"Invalid option {operation_input}")