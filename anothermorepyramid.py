rows = input("how many rows in the pyramid? ")

print("printing", rows, "rows.\n")

numbers = []

for padding in range(1, int(rows)):
    numbers.insert(padding, " ")

iter = 0
for thisrow in range(1, int(rows)+1):
    numbers.append(str(thisrow))
    if thisrow > 1:
        numbers.pop(len(numbers)-(thisrow+iter))
        numbers.insert(len(numbers)-(thisrow+iter-1), str(thisrow))
    iter = iter+1

    print(numbers)