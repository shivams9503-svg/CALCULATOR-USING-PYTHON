name= input("Enter your name: ")
print(f"Hello, {name} .")
print("Welcome to my simple calculator")
print("Firstly i will show you the result of calculation then i will show you how the program work ya how calculator work in this project")

#calultor structur
Value1 = int(input("Any number : "))
Value2 = int(input("Any number : "))
Ans= input("Enter your arithmetic operation : ")
print(Ans)
# now in this calaculaor project use condional satatement
if Ans== "+":
    print(f"Addition of {Value1} and {Value2} is : {Value1 + Value2}")
    print(f"You have entered {Ans} so your answer is this {Value1 + Value2}")
elif Ans== "-":
    print(f"Subtraction of {Value1} and {Value2} is : {Value1 - Value2}")
    print(f"You have entered {Ans} so your answer is this {Value1 - Value2}")
elif Ans== "*":
    print(f"Multiplication of {Value1} and {Value2} is : {Value1 * Value2}")
    print(f"You have entered {Ans} so your answer is this {Value1 * Value2}")
elif Ans== "/":
    print(f"Division of {Value1} and {Value2} is : {Value1 / Value2}")
    print(f"You have entered {Ans} so your answer is this {Value1 / Value2}")
else:
    print("Invalid arithmetic operation")
    print(f"You have entered {Ans} which is not a valid arithmetic operation")
    print("Please enter value1 aithmatic orperation value2")
    print("if you want to exit this program then please enter exit")
calculators = input("Hey guys if you want explanation of calculator, type YA/NO: ")
if calculators.upper() == "YA":
    print("Now firstly in NAME section used input in python and in Ans section also use input in python")
    print("Then we used condition statement like add element use if, subtract, multiply, divide use elif and use else statement to use answer to other commands")