import turtle

# Defining things
myTort = turtle.Turtle()
myTort2 = turtle.Turtle()
myTort2.color("red")
window = turtle.Screen() 
wrongAns = 0
correctAns = 0

# Drawing the head
num = input("enter a letter for the word. (Hint, there are NO repeating letters in the word)")

def drawHangman(num):
    myTort.circle(50)
    return(num)
if num == "D" or num == "R" or num == "A" or num == "G" or num == "O" or num == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman(num)
    wrongAns += 1    # wrong answers counter goes up by one when input isnt any of the letters in dragon.



# Drawing the first arm
num2 = input("enter a letter for the word.")

def drawHangman2(num2):
    myTort.forward(100)
    return(num2)
if num2 == "D" or num2 == "R" or num2 == "A" or num2 == "G" or num2 == "O" or num2 == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman2(num2)
    wrongAns += 1



# Drawing the second arm
num3 = input("enter a letter for the word.")

def drawHangman3(num3):
    myTort.left(180)
    myTort.forward(200)
    return(num3)
if num3 == "D" or num3 == "R" or num3 == "A" or num3 == "G" or num3 == "O" or num3 == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman3(num3)
    wrongAns += 1



# Drawing the body
num4 = input("enter a letter for the word.")

def drawHangman4(num4):
    myTort.right(180)
    myTort.forward(100)
    myTort.right(90)
    myTort.forward(100)
    return(num4)
if num4 == "D" or num4 == "R" or num4 == "A" or num4 == "G" or num4 == "O" or num4 == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman4(num4)
    wrongAns += 1



# Drawing the first leg
num5 = input("enter a letter for the word.")

def drawHangman5(num5):
    myTort.left(45)
    myTort.forward(100)
    return(num5)
if num5 == "D" or num5 == "R" or num5 == "A" or num5 == "G" or num5 == "O" or num5 == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman5(num5)
    wrongAns += 1



# Drawing the second leg
num6 = input("enter a letter for the word.")

def drawHangman6(num6):
    myTort.left(180)
    myTort.forward(100)
    myTort.left(90)
    myTort.forward(100)
    return(num6)
if num6 == "D" or num6 == "R" or num6 == "A" or num6 == "G" or num6 == "O" or num6 == "N":
    print("good, onto the next letter.")
    correctAns += 1
else:
    drawHangman6(num6)
    wrongAns += 1



# this is what the second turtle is for, the game over text.
if wrongAns == 6:
    print("Game over. You lose.")
    myTort2.penup()
    myTort2.home()
    myTort2.pendown()
    myTort2.write("Game over", font=("Arial", 16, "normal"))


# Correct Answers
if correctAns == 6:
    print("good, you finished the word. its DRAGON.")


# input cap, maybe
if correctAns > 0 and wrongAns > 0:
    print("sorry, you didnt get the word. try again.")


window.mainloop()
