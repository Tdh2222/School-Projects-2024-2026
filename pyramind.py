#rows = int(input("Enter number of rows: "))

#k = 0
#count=0
#count1=0

#if count > 9:
 #   spacer = "  "
#else:
 #   spacer = " "

#for i in range(1, rows+1):
 #   for space in range(1, (rows-i)+1):
  #      print("  ", end= spacer)
   #     count+=1
    
    #while k!=((2*i)-1):
     #   if count<=rows-1:
      #      print(i+k, end= spacer)
       #     count+=1
        #else:
         #   count1+=1
          #  print(i+k-(2*count1), end= spacer)
        #k += 1
    
    #count1 = count = k = 0
    
   #print()



   
   
rows = int(input("Enter number of rows: "))

k = 0
count=0
count1=0

if count > 9:
    spacer = "  "
else:
    spacer = " "

for i in range(rows):
    for j in range(rows + i):
        print(j+1, end=" ")
    print()