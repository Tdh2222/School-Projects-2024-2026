################################################
# Name: Tristan                                #
# 10/7/24      Unit 4                          #
#                                              #
# sort 3 numbers, divisible by 5 and/or 6      #
# rock, paper, or scissors, pick a card        #
# palindrome number, turtle overlap            #
################################################

import random 
import turtle
import math
#problem 1
a, b, c = eval(input("Enter 3 numbers split by commas: "))

if a < b < c:
    print(a, b, c)
if a < c < b:
    print(a, c, b)
if b < a < c:
    print(b, a, c)
if b < c < a:
    print(b, c, a)
if c < a < b:
    print(c, a, b)
if c < b < a:
    print(c, b, a)

#problem 2
problem2Number = eval(input("Give me a number: "))
if problem2Number%5==0: 
    print("Is divisble by 5")
else:
    print("Is not divisible by 5")

if problem2Number%6==0: 
    print("Is divisble by 6")
else:
    print("Is not divisible by 6")
#problem 3
rock, paper, scissors = 0, 1, 2
playerNumber = eval(input("Pick a number 0-2. 0 is rock, 1 is paper, 2 is scissors: "))
randomNumber = (random.randint(0,2))
if randomNumber == 0  and playerNumber == 2:
    print("I pick rock. you lose")
if randomNumber == 0  and playerNumber == 1:
    print("You win. I picked rock.")
if randomNumber == 0  and playerNumber == 0:
    print("Stalemate, we both picked rock.")
if randomNumber == 1  and playerNumber == 2:
    print("You win. I picked paper.")
if randomNumber == 1  and playerNumber == 0:
    print("I win, I picked paper.")
if randomNumber == 1  and playerNumber == 1:
    print("Stalemate, we both picked paper.")
if randomNumber == 2  and playerNumber == 0:
    print("You win. I picked scissors.")
if randomNumber == 2  and playerNumber == 1:
    print("I win. I picked scissors.")
if randomNumber == 2  and playerNumber == 2:
    print("Stalemate, we both picked scissors.")
#problem 4
cardNumber = (random.randint(0,13))
cardsuit = (random.randint(0,3))

if cardNumber == 0:
    cardNumber = str("Ace")
if cardNumber == 11:
    cardNumber = str("Jack")
if cardNumber == 12:
    cardNumber = str("Queen")
if cardNumber == 13:
    cardNumber = str("King")
if cardsuit == 0:
    cardsuit = str("Hearts")
if cardsuit == 1:
    cardsuit = str("Spades")
if cardsuit == 2:
    cardsuit = str("Clubs")
if cardsuit == 3:
    cardsuit = str("Diamonds")
print(cardNumber , cardsuit)
#problem 5
problem5num = str(input("Give me a 3 digit number: "))
res = str(problem5num) == str(problem5num)[::-1]
print("Is palindrome? : " + str(res))
#problem 6
Screen = turtle.Screen()
myTurtle = turtle.Turtle()
myTort2 = turtle.Turtle()
myTort3 = turtle.Turtle()
myTort4 = turtle.Turtle()
myTort5 = turtle.Turtle()
myTort3.color("red")
myTurtle.goto(250, 0)
myTurtle.goto(0,0)
myTurtle.goto(-250, 0)
myTurtle.goto(0,0)
myTurtle.goto(0, 250)
myTurtle.goto(0,0)
myTurtle.goto(0, -250)
myTurtle.goto(0,0)
myTort3.circle(2)
myTort2.penup()
coord1, coord2 = eval(input('Give me some coordinates: '))
myTort2.goto(coord1,coord2)
myTort2.pendown()
turtle2radius = eval(input("Give me the radius: "))
myTort2.circle(turtle2radius)
myTort4.penup()
coord3, coord4 = eval(input('Give me some more coordinates: '))
myTort4.goto(coord3,coord4)
myTort4.pendown()
turtle4radius = eval(input("Give me another radius: "))
myTort4.circle(turtle4radius)
distance = (((coord3 - coord1) ** 2) + ((coord4 - coord2) ** 2)) ** 0.5
if distance < turtle2radius - turtle4radius: 
    myTurtle.write("circle is inside")
elif distance > turtle2radius + turtle4radius:
    myTurtle.write("circles are not touching")
else:
    myTurtle.write("circles are overlapping")
Screen.mainloop()