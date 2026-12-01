# Problem 1 #


dict1 = {}
keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]

dict1 = dict(zip(keys, values))


print(dict1)




# Problem 2 #

dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}


dict3 = {**dict1, **dict2}
print(dict3)





# Problem 3 #

sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}

print(sampleDict['class']['student']['marks']['history'])



# Problem 4 #

employees = ['Kelly', 'Emma']
defaults = {"designation": 'Delveloper', "salary": 8000}

res = dict.fromkeys(employees, defaults)
print(res)

print(res["Kelly"])


# Problem 5 #

sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}

keys2 = ["name", "salary"]

newDict = {k: sample_dict[k] for k in keys2}
print(newDict)


# Problem 6 #

sample_dict2 = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}

keys3 = ["name", "salary"]

for k in keys3:
    sample_dict2.pop(k)
print(sample_dict2)


# Problem 7 #

sample_dict3 = {'a': 100, 'b': 200, 'c': 300}
if 200 in sample_dict3.values():
    print('200 present in a dict')


# Problem 8 #


sample_dict4 = {
  "name": "Kelly",
  "age":25,
  "salary": 8000,
  "city": "New york"
}

sample_dict4['location'] = sample_dict4.pop('city')
print(sample_dict4)


# Problem 9 #

sample_dict5 = {
  'Physics': 82,
  'Math': 65,
  'history': 75
}
print(min(sample_dict5, key=sample_dict5.get))


# Problem 10 #

sample_dict6 = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Brad', 'salary': 500}
}

sample_dict['emp3']['salary'] = 8500
print(sample_dict)
