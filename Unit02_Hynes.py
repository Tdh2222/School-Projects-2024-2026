################################################################
# Name: Tristan Hynes                                          #
#                                                              #
# Date: 9/20/24      Unit 2                                    #
#                                                              #
# Age calculator, sum of digits, initial deposit, cureent time.#                                  
################################################################

from datetime import timedelta, date, time 
import datetime
import time

current_time = datetime.datetime.now()

current_year = datetime.date.today().year

print(current_year)
print(current_time)

age = input("how old are you turning this year? ")
#random text string
print("your turning " + age + " this year? thats pretty cool ")
#problem 1
print("you were born in")
print(int(current_year) - int(age))

print("you have been alive for roughly " , int(age) * 365 , " days")
print("you have been alive for roughly " , int(age) * 12 , " months")
print("you have been alive for roughly " , int(age) * (365 * 24), " hours")
print("you have been alive for roughly " , int(age) * (365 * 24 * 60), "minutes")
"""
#we did problem 2 wrong, but I didnt want to delete the orginal code
#number = input("give me a number, 1 - 1000 ")
#number2 = input("give me another number, 1 - 1000 ")
#print(number + " plus " + number2 + " equals: ")
#print(int(number) + int(number2))
#the REAL problem 2:
""" 
sum = 0
num = input("type a 3 digit number ")
for digit in num: 
    
    sum = sum + int(digit) 

print(sum) 
#problem 3
print("    ")
final_account_value = eval(input("enter final account value: "))
annual_interest_rate = eval(input("enter annual interest rate in percent: ")) / 100 / 12
years = eval(input("enter number of years as an interger: ")) * 12
initial_deposit = final_account_value / ((1 + annual_interest_rate) ** int(years))
print("inital deposit value is: ${:.2f}" .format(initial_deposit))

#problem 4
now = datetime.datetime.now()
print(now.strftime("%H:%M:%S"))



