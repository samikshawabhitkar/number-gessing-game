import random
num = random . radiant(1,5)
attempts = 0

while attempts<3:
     print ("guess number between 1 and 5")
     guessno = int (input())
     attempts+=1
     if guessno == num:
          flag = True
          break

if flag:
     print("===============================================")
     print("CONGRATULATIONS..! YOU GUESSED CORRECT!")
     print("===============================================")
else:
     print("YOU LOST!!")