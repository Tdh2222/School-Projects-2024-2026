
import math

print("Problem 1")
#the DHS letters in aski art
print("DDDDD    HH   HH     SSSS")
print("DD  DD   HH   HH    SS    SS")
print("DD   DD  HH   HH      SS")
print("DD   DD  HHHHHHH       SS")
print("DD  DD   HH   HH        SS")
print("DD DD    HH   HH    SS   SS")
print("DDDD     HH   HH     SSSS")

print("Problem 2")
#big equation using PEMDAS
print ((58 * 42 - 35 * 55 - 11)/(14 - 4))

print("problem 3")
#basic math
print(1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9)

print("problem 4")
#circle equations

print("the area of a circle with a radius of 13.86 is:")

print(math.pi * 13.86**2)

print("problem 5")
#more geometry related math
print("the area of a rectangle with side lengths of 4.5 and 7.5 is:")
print(4.5 * 7.5)
print("perimeter")
print(4.5 + 4.5 + 7.5 + 7.5)

print("problem 6")
#difficult population problem
#current population is 312,032,486
#8.6 births a minute
#4.6 deaths a minute
#1.3 immigrants a minute
#4,505,142 births a year
#242,584,006 deaths a year
#immigrants a year 700800

print("the current population is 312,032,486")
seconds_per_year = (((60 * 60) * 24) * 365)
equiation = str(seconds_per_year // 7)
death_rate = str(seconds_per_year // 13)
immigration_rate = str(seconds_per_year // 45)
current_population = (312032486)
population_gain = (4505142 + 700800 - 2425846)
print(equiation + " birth rates per year")
print("deathes per year: " + death_rate)
print("Immigration rate: " + immigration_rate)
print("US population: " + str(312032486))
print("US population at the end of the year: " + str(current_population + 450142 + 700800 - 2425846))
print("US population in two years:")
print(str(current_population + (population_gain * 2)))
print("Us population in 3 years")
print(current_population + 2 + (population_gain + 3 ))
#print("the population went up by: " + str(population_gain))
print("the US population in four years:")
print(current_population + 3 + (population_gain * 4 ))
print("US population in 5 years:")
print(current_population + 4 + (population_gain * 5 ))
