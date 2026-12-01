##############################################################################
# Name: Tristan Hynes                                                        #
# Date: 12/3/24      Unit 7                                                  #
#                                                                            #
# count digits, smallest index of list, list shuffle, revise selection sort  #
# bubble sort, merge sort, locker problem, turtle hangman                    #
##############################################################################


import random

#problem 1. create a list of 1000 numbers, 0-9, return how many of each number is found in the list.
print("problem 1. random list of 100 numbers 0-9")
print(" ")
randomNum = random.randint(0,9)
myList = []

numof9 = 0
numof8 = 0
numof7 = 0
numof6 = 0
numof5 = 0
numof4 = 0
numof3 = 0
numof2 = 0
numof1 = 0
numof0 = 0

for i in range(1000):
    myList.append(random.randint(0,9))

for number in myList:
    if number == 0:
        numof0 += 1

for number in myList:
    if number == 1:
        numof1 += 1

for number in myList:
    if number == 2:
        numof2 += 1

for number in myList:
    if number == 3:
        numof3 += 1

for number in myList:
    if number == 4:
        numof4 += 1

for number in myList:
    if number == 5:
        numof5 += 1

for number in myList:
    if number == 6:
        numof6 += 1

for number in myList:
    if number == 7:
        numof7 += 1

for number in myList:
    if number == 8:
        numof8 += 1

for number in myList:
    if number == 9:
        numof9 += 1

print("there are" , numof0, "0's in the list")
print("there are" , numof1, "1's in the list")
print("there are" , numof2, "2's in the list")
print("there are" , numof3, "3's in the list")
print("there are" , numof4, "4's in the list")
print("there are" , numof5, "5's in the list")
print("there are" , numof6, "6's in the list")
print("there are" , numof7, "7's in the list")
print("there are" , numof8, "8's in the list")
print("there are" , numof9, "9's in the list")
print(" ")
#problem 2. find the postion of the smallest number in the list.

print("problem 2. find the index of the smallest output.")
print(" ")
prob2List = []
def indexOfSmallestElement(lst):    #back to stupid functions.... :(
    for i in range(15):
        lst.append(random.randint(0,100))
    return(lst)
print(indexOfSmallestElement(prob2List))    #this and the rest of it needs to be in the function
print(" ")
smallest = prob2List[0]
for num in prob2List:
    if num < smallest:
        smallest = num
print("the smallest number in the list is: ", smallest)
index = prob2List.index (smallest)

print("at position", index)        

#problem 3. random list of 10 numbers 1-100, sorted from least to greatest.
print(" ")
print("Problem 3. list shuffle, least to greatest.")
print(" ")

myList.clear()
for i in range(10):
    myList.append(random.randint(0,100))
print(f'The initial list is: {myList}')

myList.sort()
print(f'The sorted list is: {myList}')

def shuffle(lst):
    for num in myList:
        amount = len(myList)
        num = (random.sample(lst, amount))  # new random function, sample.
        lst = num
        print(f"The shuffled list is : {num}")
        return(myList)
    return(newList)

shuffle(myList)

#Problem 4: Revise Selection Sort, with Aaron's code.
print()
print("Problem 4: Revise Selection Sort")
print()

#sorts list
#starts at beginning of list
#finds smallest number in list and swaps with first item
#next smallest is swapped with next index in list
def selectionSortsm(lst):
  swaps = 0  #swaps counts how many times numbers were swapped to get the list in order
  for i in range(len(lst)):
    # Find the minimum in the lst[i : len(lst)]
    currentMin = lst[i]
    currentMinIndex = i
    
    #looks to see if there is a smaller number in the list and sets that to the smallest if it finds it
    for j in range(i + 1, len(lst)):
      if currentMin > lst[j]:
        currentMin = lst[j]
        currentMinIndex = j
    
    # Swap lst[i] with lst[currentMinIndex] if necessary
    if currentMinIndex != i:
      lst[currentMinIndex] = lst[i]
      lst[i] = currentMin
      swaps += 1
  print("Swaps", swaps)


"""Largest to Smallest"""

def selectionSortlg(lst):
  swaps = 0  #swaps counts how many times numbers were swapped to get the list in order
  for i in range(len(lst) - 1, 0, -1):
    # Find the minimum in the lst[i : len(lst)]
    currentMin = lst[i]
    currentMinIndex = i
    #looks to see if there is a smaller number in the list and sets that to the smallest if it finds it
    for j in range(i -1, -1, -1):
      if currentMin < lst[j]:
        currentMin = lst[j]
        currentMinIndex = j
    # Swap lst[i] with lst[currentMinIndex] if necessary
    if currentMinIndex != i:
      lst[currentMinIndex] = lst[i]
      lst[i] = currentMin
      swaps += 1
  print("Swaps", swaps)

"create lists and sort with functions"


OrderList = []
for i in range(10):
    OrderList.append(random.randint(0,100))

OrderList2 = OrderList.copy()

selectionSortsm(OrderList)
print(OrderList)
print()

selectionSortlg(OrderList2)
print(OrderList2)

#problem 5. bubble sort.
bubbleList = []
for i in range(10):
    bubbleList.append(random.randint(0,100))
def bubbleSort(lst):
    swaps = 0
    sorted = False
    while not sorted:
        swapped = False
        for i in range(len(lst)-1):
            if lst[i] > lst[i + 1]:
                lst[i], lst[i+1] = lst[i+1], lst[i]
                swaps += 1
                swapped = True
        if swapped == False:
            sorted = True
    print("amount of swaps is: ", swaps)
    print(" ")
    return(lst)
print(" ")
print("problem 5: bubble sort")
print(" ")
print("regualr:")
print(bubbleList)
print(" ")
print("sorted with bubble sort:")
print(bubbleSort(bubbleList))


#Problem 6: Merge Sort, taken from Aaron, again :(
print()
print("Problem 6: Merge Sort")
print()

#first list
merge1 = []
for i in range(5):
   merge1.append(random.randint(0,100))


#second list
merge2 = []
for i in range(5):
   merge2.append(random.randint(0,100))


def merge(lst1, lst2):
    mergedList = []
    while lst1 and lst2:
        if lst1[0] < lst2[0]:
        
            mergedList.append(lst1.pop(0))
                
        else:
            mergedList.append(lst2.pop(0))

    mergedList.extend(lst1)
    mergedList.extend(lst2)
    print(mergedList)
    return(mergedList)
    
print("The two lists unsorted")
print(f"{merge1} and {merge2}")
print()

merge1.sort()
merge2.sort()
print("The two lists sorted:")
print(f"{merge1} and {merge2}")
print()

print("The two lists merged together and sorted:")
mergedList = merge(merge1, merge2)
print(" ")
print("problem 7. locker problem.")
print(" ")

#problem 7

lockerList = [False for x in range(101)]

for student in range(1,101):

    for step in range(student, 101, student):
        if lockerList[step]:
            lockerList[step] = False
        else:
            lockerList[step] = True

for item in range(101):
    if lockerList[item]:
        print(f"Locker {item} is open")
 
print("  ")
 