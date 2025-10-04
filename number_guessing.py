
import random

lowest_num=1
highest_num=100


answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True

print("Welcome to Number Guessing Game!")
print(f'Select a number between {lowest_num} and {highest_num}')

while is_running:
    guess=input('Player, enter your guess:')
    if guess.isdigit():
       guess=int(guess)
       guesses+=1

       if guess<lowest_num or guess>highest_num:
           print('that number is out of range')
           print(f'Please, Select a number between {lowest_num} and {highest_num}')
       elif guess<answer:
         print('you guessed too low, try again')
       elif guess>answer:
             print('you guessed too high,try again')
       else:
           print("Congratulations, you guessed right!")
           print(f'Number of guesses: {guesses}')
           is_running=False

    else:
        print('Invalid entry,try again')
        print(f' Please, Select a number between {lowest_num} and {highest_num}')



