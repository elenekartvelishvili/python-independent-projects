

import random

dice_art={
    1:("┌─────────┐",
       "│         │",
       "│    ●    │",
       "│         │",
       "└──────── ┘"),
    2:("┌─────────┐",
       "│ ●       │",
       "│         │",
       "│       ● │",
       "└──────── ┘"),
    3:("┌─────────┐",
       "│ ●       │",
       "│    ●    │",
       "│       ● │",
       "└──────── ┘"),
    4:("┌─────────┐",
       "│ ●     ● │",
       "│         │  ",
       "│ ●     ● │",
       "└──────── ┘"),
    5:("┌─────────┐",
       "│ ●     ● │",
       "│    ●    │",
       "│ ●     ● │",
       "└──────── ┘"),
    6:("┌─────────┐",
       "│ ●  ●  ● │",
       "│         │",
       "│ ●  ●  ● │",
       "└──────── ┘"),

}


dice=[]
total=0
num_of_dice=int(input('How many dice do you want to roll?:'))

for die in range(num_of_dice):
   dice.append(random.randint(1,6))

print(f"--------------- your dice looks like this: {dice}---------------------")
for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)


for roll in dice:

    total+=roll

print(f" total : {total} ")


