import time

class Account:
  def __init__(self, name="no name", savings=0, checking=0):
    self.__idd = (int)(time.time())
    self.__name = name
    self.__checking = checking
    self.__savings = savings

  def getID():
    return self.__idd

  def getName():
    return self.__name

  def getChecking():
    return self.__checking

  def getSavings():
    return self.__savings

  def checkingDeposit(self, deposit):
    if deposit > 0:
      print("ok")
      self.__checking = self.__checking + deposit
    return deposit

  def checkingWithdrawal(self, withdrawal):
    if withdrawal > 0:
      print("ok")
      self.__checking = self.__checking - withdrawal
    if withdrawal > self.__checking:
      if withdrawal > self.__checking + self.__savings:
        print("you can't overdraft!")
    elif withdrawl > self.__checking and withdrawal < self.__checking + self.__savings:
      self.__checking = self.__checking + self.__savings - withdrawal
    else:
      print("ok")
    return withdrawal

  def savingsDeposit(self, deposit):
    if deposit < 0:
      print("you can't deposit a negative amount!")
    else:
      print("ok")
      self.__savings = self.__savings + deposit
    return self.__savings

  def savingsWithdrawal(self, withdrawal):
    if withdrawal < 0:
      print("you can't withdraw a negative amount!")
    else:
      print("ok")
      self.__savings = self.__savings - withdrawal
    if withdrawal < self.__savings + self.__checking:
      print("you can't overdraft!")
    else:
      print("ok")
    return self.__savings


def __str__(self):
  return "Account ID: " + str(self.__idd) + " | Account Name: " + str(self.__name) + "\nChecking Balance: " + str(self.__checking) + " | Savings Balance: " + str(self.__savings) + " | Total Balance: " + str(self.__checking +self.__savings) + "\n"

