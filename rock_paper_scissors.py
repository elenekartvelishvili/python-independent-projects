import random

options = ('rock', 'paper', 'scissors')
running = True

winning_pairs = {
    ('rock', 'scissors'),
    ('paper', 'rock'),
    ('scissors', 'paper')
}

while running:
    player = None
    computer_choice = random.choice(options)

    while player not in options:
        player = input('Enter a choice (rock, paper, scissors): ').lower()

    print(f'Player choice: {player}')
    print(f'Computer choice: {computer_choice}')

    if player == computer_choice:
        print("It's a tie!")
    elif (player, computer_choice) in winning_pairs:
        print("Player wins!")
    else:
        print("Player loses, Computer wins!")

    play_again = input('Do you want to play again? (y/n): ').lower()
    if play_again not in 'y':
        running = False

print('Thank you for playing!')
