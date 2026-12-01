#####################################################################################
# Name: Tristan Hynes                                                               #  
# Date: 1/8/25      Unit 8                                                          # 
#                                                                                   #
# Rectangle & RectanglePrivate, Account, Student, StopWatch, Line & LinearEquation. #   
#                                                                                   #
#####################################################################################

import time

############################ ONE ########################
  
def prob1():
  from Rectangle import Rectangle
  from RectanglePrivate import RectanglePrivate

  print("\n\n")
  print("Problem #1 - Rectangle Class\n")

  rect1 = Rectangle(4,40)
  print("Width:", rect1.width, "| Height:", rect1.height, "| Area:", rect1.getArea(), "| Perimeter:",rect1.getPerimeter())
  print(rect1, "\n")

  print("\n")
  
  rect2 = RectanglePrivate(20.5,35.5)
  print(rect2, "\n")
  rect2.width = 70
  print(rect2)


############################ TWO ########################

def prob2():
  from Account import Account

  print("\n\n")
  print("Problem #2 - Account Class\n")
  print()
  user = Account("Tristan", 2000, 1000)
  print(user, "\n")
  print()

  print("deposit -200 into checking")
  user.checkingDeposit(-200)
  print(user, "\n")
  print()

  print("deposit 200 into checking")
  user.checkingDeposit(200)
  print(user, "\n")
  print()

  print("withdraw 5000 into checkingwithdrawal.")
  user.checkingWithdrawal(5000)
  print(user, "\n")
  print()

  print("withdraw -1000")
  user.checkingWithdrawal(-1000)
  print(user, "\n")
  print()

  print("withdraw 500 checking")
  user.checkingWithdrawal(500)
  print(user, "\n")
  print()

  print("deposit -200 savingsdeposit")
  user.savingsDeposit(-200)
  print(user, "\n")
  print()

  print("deposit 200 savingsdeposit")
  user.savingsDeposit(200)
  print(user, "\n")
  print()

  print("deposit 5000 savingswithdrawal")
  user.savingsWithdrawal(5000)
  print(user, "\n")
  print()

  print("deposit 500 savingswithdrawal")
  user.savingsWithdrawal(500)
  print(user, "\n")
  print()

  print("deposit 1800 checkingWithdrawal")
  user.checkingWithdrawal(1800)
  print(user, "\n")
  print()

print()


############################ THREE ########################

def prob3():
  from Student import Student
  student = Student()

  student.setName()

  studentGrade = input("what is your graduating year? ")
  student.setGradYear(studentGrade)

  studentTown = str(input("what is your town? "))
  student.setTown(studentTown)

  AddingClasses = True
  while AddingClasses == True:
    aclass = input("give a class your in. ")

    ascore = input("give your grade in that class. ")

    student.addClass(aclass, ascore)

    Continue = input("would you like to add more? ")
    if Continue == "YES":
      AddingClasses = True
    if Continue == "NO":
      AddingClasses = False

  print()
  print(student, "\n")


############################ FOUR #########################

def prob4():
  from StopWatch import StopWatch
  
  testClock = StopWatch()

  testClock.start()
  x = 0
  for i in range(1, 1000000):
    x += i
  testClock.stop()

  print("start time: ", testClock.getStartTime())
  print(f"sum of loop: {x}")
  print("elapsed time: ", testClock.getElapsed())
  print("end time: ", testClock.getEndTime())

  testClock.start()
  for i in range(10, 0, -1):
    print(i)
    time.sleep(1)
  testClock.stop()
  print(f"start time: {testClock.getStartTime()}")
  print(f"elapsed time: {testClock.getElapsed()}")
  print(f"end time: {testClock.getEndTime()}\n")


############################ FIVE #########################

def prob5():
  import turtle
  from LinearEquation import Line, LinearEquation

  window = turtle.getscreen()

  line1 = Line(200,200,0,0)
  line2 = Line(0,200,200,0)

  line3 = Line(-250,250,0,0)
  line4 = Line(-250,0,0,250)

  line5 = Line(100,0,0,-100)
  line6 = Line(0,-10,200,-200)

  line7 = Line(-100,0,0,-100)
  line8 = Line(-200,0,0,-200)

  lq1 = LinearEquation(line1, line2)
  lq1.drawGraph()
  lq1.drawVertex()

  lq2 = LinearEquation(line3, line4)
  lq2.drawVertex()

  lq3 = LinearEquation(line5, line6)
  lq3.drawVertex()

  lq4 = LinearEquation(line7, line8)
  lq4.drawVertex() 


  line1.drawLine("blue")
  line2.drawLine("red")

  line3.drawLine("green")
  line4.drawLine("purple")

  line5.drawLine("green")
  line6.drawLine("blue")

  line7.drawLine("gold")
  line8.drawLine("red")

  print(line1)
  print(line2)
  print(f"Line 1 M: {line1.getM()}")
  print(f"Line 2 M: {line2.getM()}")
  print(f"Line 1 B = {line1.getB()}")
  print(f"Line 2 B = {line2.getB()}")

  print()
  print()

  print(line3)
  print(line4)
  print(f"Line 3 M: {line3.getM()}")
  print(f"Line 4 M: {line4.getM()}")
  print(f"Line 3 B = {line3.getB()}")
  print(f"Line 4 B = {line4.getB()}")

  print()
  print()

  print(line5)
  print(line6)
  print(f"Line 5 M: {line5.getM()}")
  print(f"Line 6 M: {line6.getM()}")
  print(f"Line 5 B = {line5.getB()}")
  print(f"Line 6 B = {line6.getB()}")

  print()
  print()

  print(line7)
  print(line8)
  print(f"Line 7 M: {line7.getM()}")
  print(f"Line 8 M: {line8.getM()}")
  print(f"Line 7 B = {line7.getB()}")
  print(f"Line 8 B = {line8.getB()}")

  window.mainloop()


prob1()
prob2()
prob3()
prob4()
prob5()