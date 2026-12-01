##################################################################
# Tristan Hynes                                                  #
# 9/30/24     Unit 3                                             #
#                                                                #
# ASCII characters, patroll appliation, random uppercase letter, #                                     
##################################################################

import time
import turtle 
#problem 1
uppercharacter = eval(input("give me a number, 65-90 "))
lowercharacter = eval(input("now give me a number between 97 and 122 "))
print("your first numbers ASCII character is: ", chr(uppercharacter))
print("and heres the lower case character for that is: ", ord(chr(uppercharacter + 32)))

print("your first numbers ASCII character is: ", chr(lowercharacter))
print("and heres the upper case character for that is: ", ord(chr(lowercharacter - 32)))
#problem 2
employee_name = input("what is your name? ")
number_of_hours_worked = eval(input("how many hours have you worked? "))
hourly_pay_rate = eval(input("whats your hourly pay rate? "))
federal_tax = eval(input("whats your federal tax withholing rate? ")) / 100
state_tax = eval(input("whats your state tax with holding rate? ")) / 100
print("employee name: ", employee_name)
print("hours worked: ", number_of_hours_worked)
print("pay rate: $", hourly_pay_rate)
print("gross pay: $", number_of_hours_worked * hourly_pay_rate)
print("deductions: ")
print("  federal withholding " , federal_tax * (number_of_hours_worked * hourly_pay_rate))
print("  state withholding ", state_tax * (number_of_hours_worked * hourly_pay_rate))
print("  total deduction: ", ((number_of_hours_worked * hourly_pay_rate) * federal_tax) + (number_of_hours_worked * hourly_pay_rate) * state_tax)
print("net pay: $", (number_of_hours_worked * hourly_pay_rate) - (((number_of_hours_worked * hourly_pay_rate) * federal_tax) + (number_of_hours_worked * hourly_pay_rate) * federal_tax))
#problem 3
timeNow = time.time()
print(timeNow)

modTime = int(timeNow % 35)
adjustedValue = (modTime + 65)
print(adjustedValue)
print("the letter is:")
print(chr(adjustedValue))
#problem 4
problem_4_word = ("princiPle")
problem_4_word = (problem_4_word.replace("Ple", "pal"))
problem_4_word = problem_4_word.capitalize()
print(problem_4_word)
#problem 5
Screen = turtle.Screen()
myTurtle = turtle.Turtle()
myTort2 = turtle.Turtle()
myTort3 = turtle.Turtle()
myTort4 = turtle.Turtle()
myTort5 = turtle.Turtle()
myTurtle.color("blue")
myTort2.color("gold1")
myTort3.color("black")
myTort4.color("green")
myTort5.color("red")
myTurtle.pensize(4)
myTort2.pensize(4)
myTort3.pensize(4)
myTort4.pensize(4)
myTort5.pensize(4)
myTurtle.circle(50)
myTort2.penup()
myTort2.goto(50, -50)
myTort2.pendown()
myTort2.circle(50)
myTurtle.penup()
myTurtle.goto(48, 54)
myTurtle.left(90)
myTort3.penup()
myTort3.goto(115, 0)
myTort3.pendown()
myTort3.circle(50)
myTort2.penup()
myTort2.goto(66, 57)
myTort2.left(90)
myTort4.penup()
myTort4.goto(160, -50)
myTort4.pendown()
myTort4.circle(50)
myTort3.penup()
myTort3.goto(165, 55)
myTort3.left(90)
myTort5.penup()
myTort5.goto(220, 0)
myTort5.pendown()
myTort5.circle(50)
Screen.exitonclick()