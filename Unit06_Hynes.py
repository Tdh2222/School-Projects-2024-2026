######################################################################### Bulbasaur
# Name: Tristan Hynes                                                   # Ivysaur                                              
# Date: 11/8/24      Unit 6                                             # Venusaur                                                                                     
#                                                                       # Charmander                                                 
# sum of digits, sort 3 numbers, display characters, palindrome number, # Charmeleon
# palindrome prime, emrip, Turtle draw shapes                           # Charizard
######################################################################### Squirtle
import math                                                             # Wartortle
import random                                                           # Blastoise
import turtle                                                           # Caterpie
                                                                        # Metapod
#problem 1. sum of digits using def                                     # Butterfree
num = eval(input("give me number larger than 0: "))                     # Weedle
                                                                        # Kakuna
def sum_of_digits(numb):                                                # Beedrill
    sum = 0                                                             # Pidgy
                                                                        # Pidgeotto
    for digit in str(num):                                              # Pidgeot
        sum = sum + int(digit)                                          # Ratatta
    print("sum is", sum)                                                # Raticate
                                                                        # Spearow
                                                                        # Fearow
sum_of_digits(num)                                                      # Ekans
                                                                        # Arbok
                                                                        # Pikachu
                                                                        # Raichu
#problem 2. arranging numbers small to large, from unit 4, but using functions. # Sandshrew
                                                                                # Sandslash 
def displaySortedNumbers(num1, num2, num3):                                     # Nidoran F
                                                                                # Nidorino F
#with functions, you tell the program what to do with the information before you tell it what the information is. # Nidoqueen
    if a < b < c:                                                       # Nidoran M
        return(a, b, c)                                                 # Nidorino M
    if a < c < b:                                                       # Nidoking
        return(a, c, b)                                                 # Clefairy
    if b < a < c:                                                       # Clefable
        return(b, a, c)                                                 # Vulpix
    if b < c < a:                                                       # Ninetails
        return(b, c, a)                                                 # Jiggilypuff
    if c < a < b:                                                       # Wiggilytuff
        return(c, a, b)                                                 # Zubat
    if c < b < a:                                                       # Crobat
        return(c, b, a)                                                 # Oddish
a, b, c = eval(input("Enter 3 numbers split by commas: "))              # Gloom
                                                                        # Vileploom
print(displaySortedNumbers(a, b, c))  #here is the function being used. its like putting all the code you need into a package, and then using that package for later purposes with all the code in it. # Paras
                                                                        # Parasect
#problem 3. display characters                                          # Venonat
ch1, ch2, numPerLine = 0, 0, 0                                          # Venomoth
def printChars(ch1, ch2, numPerLine):                                   # Diglet
    ch1 = input("give me a letter: ")                                   # Dugtrio
    ch2 = input("give me another letter: ")                             # Meowth
    numPerLine = eval(input("enter a number for the lines you want: ")) # Persian
    counter = 0                                                         # Psyduck
    chars_per_line = numPerLine                                         # Golduck
    if ord(ch1) > ord(ch2):                                             # Mankey
        character_order = map(chr, range(ord(ch2), ord(ch1)))           # Primeape
    if ord(ch2) > ord(ch1):                                             # Growlithe
        character_order = map(chr, range(ord(ch1), ord(ch2)))           # Arcainine
                                                                        # Poliwag
    #print(*character_order)                                            # Poliwhirl
                                                                        # Poliwrath
    #print(ch1, ch2, numPerLine)                                        # Abra
    #return(ch1, ch2, numPerLine)                                       # Kadabra
    if ord(ch2) > ord(ch1):                                             # Alakazam
        for letter in range(ord(ch1), ord(ch2) + 1):                    # Machop
            print(chr(letter), end =' ')                                # Machoke
            counter += 1                                                # Machamp
            if counter >= numPerLine:                                   # Bellsprout
                print()                                                 # Weepingbell
                counter = 0                                             # Victorybell
    if ord(ch1) > ord(ch2):                                             # Tentacool
        for letter in range(ord(ch2), ord(ch1) + 1):                    # Tentacrool
            print(chr(letter), end =' ')                                # Geodude
            counter += 1                                                # Gravler
            if counter >= numPerLine:                                   # Golem
                print()                                                 # Ponyta
                counter = 0                                             # Rapidash
printChars(ch1, ch2, numPerLine)                                        # Slowpoke
                                                                        # Slowbro
                                                                        # Magnamite
                                                                        # Magnoton
#problem 4 Aaron's code doesnt suck that badly trust me                 # Farfetched
                                                                        # Dodou
def reverseInt(inp):                                                    # Dotrio
    reverseInp = str()                                                  # Seel
    for digit in str(inp):                                              # Dewgong
        reverseInp = digit + reverseInp                                 # Grimer
    return int(reverseInp)                                              # Muk
                                                                        # Shellder
def isPalindrome(inp):                                                  # Cloyster
    return int(inp) == reverseInt(inp)                                  # Gastly
                                                                        # Haunter
inp = input("give me a number: ")                                       # Gengar
                                                                        # Onix
print(isPalindrome(inp))                                                # stupid yellow fuck
                                                                        # stupid yellow fuck
                                                                        # Craby
                                                                        # Kingler
#problem 5. Aarons code, fixed.                                         # Voltorb
                                                                        # Electorb
def isPrime(num):                                                       # Eggsecute
    PrimeCounter = 0                                                    # Executour
    if num > 1:                                                         # Cubone
        for i in range(2, (num//2)+1):                                  # Marrowhack
            if (num % i) == 0:                                          # Hitmonlee
                break                                                   # Hitmonchan
        else:                                                           # Lickitounge
            return True                                                 # Coffing
                                                                        # Weezing
                                                                        # Rhydon
def palindromicPrime(NumOfPrimes):                                      # Rhyhorn
    PrimeCounter = 0                                                    # Chansey
    LineCounter = 0                                                     # Tanglea
    num = 2                                                             # Kangaskon
    while PrimeCounter < NumOfPrimes:                                   # Horsey
        if isPrime(num) and isPalindrome(num):                          # Seadra
            print(f"{num:5}", end=" ")                                  # Goldeen
            PrimeCounter += 1                                           # Seaking
            LineCounter += 1                                            # Staryou
            if LineCounter == 10:                                       # Starme
                print()                                                 # Mr. Mime
                LineCounter = 0                                         # Scyther
        num += 1                                                        # Jynx
    print()                                                             # Electabuzz
    print("Done")                                                       # Magmar
                                                                        # Pinser
                                                                        # Taurous
NumofPrimes = eval(input("How many palindromic primes do you want to see? ")) # Magicarp
isPrime(num)                                                            # Gyradose
palindromicPrime(NumofPrimes)                                           # Lapras
                                                                        # Ditto
#problem 6. non palindromic prime whos reverse is prime.                # Eevee
                                                                        # Vaporeon
PrimeCounter = 0                                                        # Jolteon
LineCounter = 0                                                         # Flareon
num = 2                                                                 # Porygon
while PrimeCounter < 120:                                               # Omanyte
    if isPrime(num):                                                    # Omastar
        if isPrime(reverseInt(num)):                                    # Kabuto
            print(f"{num:5d}", end=" ")                                 # Kabutops
            PrimeCounter += 1                                           # Aerodactyle
            LineCounter += 1                                            # Snorlax
            if LineCounter == 10:                                       # Articuno
                print('')                                               # Zapdos
                LineCounter = 0                                         # Moltres
    num += 1                                                            # Dratini
                                                                        # Dragonair
                                                                        # Dragonite
                                                                        # Mewtwo
print("Done")     #151 lines of code! like the original 151 Pokémon     # Mew