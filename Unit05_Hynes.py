##########################################################################################################
# Name: Tristan                                                                                          #
# 10/17/24           Unit 5                                                                              # 
#                                                                                                        #                                                                                                        
# clock countdown, divisible by 5 or 6, display a pyramid, math game, number guessing game, random turtle#
##########################################################################################################

#problem 1
import time
import math
import random
import turtle

myVar = eval(input("give me a number to count down from: "))
for i in range(myVar, 0, -1):
   time.sleep(1)
   print(i)

#problem 2
print("list of all numbers between 100 and 1000 that are divisble by 5 or 6.")
count = 0
for number in range(100, 1001):
   if number % 5 == 0 or number % 6 ==0:
      if count < 9:
         print(number, end=" ")
         count = count + 1
         
         
      else:
         print(number)
         count = 0
   
#problem 3
userNumber = 0

while userNumber < 1 or userNumber > 15:
   userNumber = eval(input("enter a number between 1 and 15 for the pyramid: "))
if userNumber > 15:
   print("No, try again.")
   userNumber = eval(input("enter a number between 1 and 15 for the pyramid: "))
if userNumber < 1:
   print("No, try again.")
   userNumber = eval(input("enter a number between 1 and 15 for the pyramid: "))

spacer = "   "
spacer2 = " "
if userNumber > 9:
   spacer = "   "
   spacer2 = " "
spacer3 = ""

print("the number entered is: ", userNumber)
print()

currentNumber = 1
for row in range(1, userNumber+1):
   if row == 1:
      print(spacer * (userNumber - currentNumber), currentNumber)

   elif row >=1:
      print(spacer * (userNumber - currentNumber), currentNumber, end='')
      for i in range(1, currentNumber):
         if(currentNumber-i) < 9:
            print(spacer2, (currentNumber-i), end='')
         else:
            print(spacer3, (currentNumber-i), end='')

      for i in range(currentNumber, 1, -1):
         if(currentNumber-i+2) < 9:
            print(spacer2, (currentNumber - i)+2, end='')
         else:
            print(spacer3, (currentNumber - i)+2, end='')
      print()
   
   currentNumber += 1
#problem 4 
problem_type = input("addition, subtraction, or both?(A for addition, S for subtraction, B for both). if you get 5 correct, you win. but get 3 wrong, and you lose. ").upper()
right_answers = 0
wrong_answers = 0
#addition part
while problem_type == "A":
   num1 = (random.randint(0,9))
   num2 = (random.randint(0,9))
   problem_addition = (num1 + num2)
   print("solve this problem: ", str(num1), "+", str(num2))
   answer = eval(input())
   if answer == problem_addition:
      print("correct")
      right_answers += 1
   else:
      print("incorrect")
      wrong_answers += 1

   if right_answers == 5:
      print("you win.")
      break
   if wrong_answers == 3:
      print("sorry, you lose")
      break

#subtraction part, negative numbers allowed
neg_or_pos = input("do you want negative answers? ")
while problem_type == "S":
   if neg_or_pos == "yes":
      num1 = random.randint(0,9)
      num2 = random.randint(0,9)
      problem_subtraction = (num1 - num2)
      print("solve this problem: ", str(num1), "-", str(num2))
      answer = eval(input())
      if answer == problem_subtraction:
         print("correct")
         right_answers += 1
      else:
         print("incorrect")
         wrong_answers += 1
   if right_answers == 5:
      print("you win.")
      break
   if wrong_answers == 3:
      print("sorry, you lose")
      break
#subtraction part, no negative numbers allowed
   if neg_or_pos == "no":
      num1 = random.randint(0,9)
      num2 = random.randint(0,num1)
      problem_subtraction = (num1 - num2)
      print("solve this problem: ", str(num1), "-", str(num2))
      answer = eval(input())
      if answer == problem_subtraction:
         print("correct")
         right_answers += 1
      else:
         print("incorrect")
         wrong_answers += 1
   if right_answers == 5:
      print("you win.")
      break
   if wrong_answers == 3:
      print("sorry, you lose")
      break
#both part
while problem_type == "B":
   num1 = (random.randint(0,9))
   num2 = (random.randint(0,9))
   add_or_sub = (random.randint(1,2))
   if add_or_sub == 1:
      problem_addition = (num1 + num2)
      print("solve this problem: ", str(num1), "+", str(num2))
      answer = eval(input())
      if answer == problem_addition:
         print("correct")
         right_answers += 1
      else:
         print("incorrect")
         wrong_answers += 1
   if add_or_sub == 2:
      problem_subtraction = (num1 - num2)
      print("solve this problem: ", str(num1), "-", str(num2))
      answer = eval(input())
      if answer == problem_subtraction:
         print("correct")
         right_answers += 1
      else:
         print("incorrect")
         wrong_answers += 1
            
   if right_answers == 5:
      print("you win.")
      break
   if wrong_answers == 3:
      print("sorry, you lose")
      break
   if problem_type == "skip":
      break
#problem 5. my code wanst behaving.... this is also Aaron's code. AND IT SUCKS
usernumber = eval(input("Input a number between 1-100: "))

#setting variables
low = 1
high = 100
computerguess = random.randint(low,high)

while usernumber >=1 or usernumber <= 100:
    
    print("I guessed", computerguess, "should my guess be higher, lower, or correct? H for higher, L for lower, C for correct: ")
    userinput = input()
    if userinput == "H":
        low = computerguess
    if userinput == "L":
        high = computerguess
    if userinput == "C":
        print("Yay! I got it correct!")
        break
    if userinput == "skip":
        break

    computerguess = random.randint(low,high)
#problem 6 (Aaron's code, I literally just copied it, im sorry)   
#importing libraries
import turtle, random

myturtle = turtle.Turtle()
myTort2 = turtle.Turtle()
myTort3 = turtle.Turtle()
myTort4 = turtle.Turtle()
window = turtle.Screen()
#grid system
myturtle.goto(300,0)
myturtle.goto(-300,0)
myturtle.goto(0,0)
myturtle.goto(0,300)
myturtle.goto(0,-300)

myturtle.speed(100)
myTort2.speed(100)
myTort3.speed(100)
myTort4.speed(100)
#circles


for i in range(100):
    #colors
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    turtle.colormode(255)
    #random coordinates
    circleX = random.randint(-290,-10)
    circleY = random.randint(10,290)
    #taking action
    myturtle.pencolor(red, green, blue)
    myturtle.penup()
    myturtle.goto(circleX,circleY)
    myturtle.pendown()
    myturtle.circle(10)
    myturtle.penup()
for i in range(100):
    triangleX = random.randint(40, 260)
    triangleY = random.randint(40, 260)
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    myTort2.pencolor(red, green, blue)
    myTort2.penup()
    myTort2.goto(triangleX, triangleY)
    myTort2.pendown()
    myTort2.left(90)
    myTort2.forward(60) 
    myTort2.right(120)
    myTort2.forward(60)
    myTort2.right(120)
    myTort2.forward(60)
    myTort2.penup()
    myTort2.home()
for i in range(100):
    rtriangleX = random.randint(-265, -40)
    rtriangleY = random.randint(-270, -45)
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    myTort3.pencolor(red, green, blue)
    myTort3.fillcolor(red, green, blue)
    myTort3.penup()
    myTort3.home()
    myTort3.goto(rtriangleX, rtriangleY)
    myTort3.pendown()
    myTort3.begin_fill()
    myTort3.forward(38) 
    myTort3.left(90)
    myTort3.forward(48)
    myTort3.left(142)
    myTort3.forward(60)
    myTort3.end_fill()
for i in range(100):
    lineY = random.randint(-250, -40)
    lineX = random.randint(2, 250)
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    myTort4.pencolor(red, green, blue)
    myTort4.penup()
    myTort4.goto(lineX, lineY)
    myTort4.pendown()
    randomDirection = random.randint(1,180)
    myTort4.left(randomDirection)
    myTort4.forward(53) 
     
window.mainloop()


