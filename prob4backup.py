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
while problem_type == "S":
   neg_or_pos = input("do you want negative answers? ")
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