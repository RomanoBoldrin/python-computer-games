'''
S = SHIP
X = HIT
O = MISS
~ = WATER
'''

import os
import subprocess

letters_to_numbers: dict[str, int] = {
    'A': 0,
    'B': 1,
    'C': 2,
    'D': 3,
    'E': 4,
    'F': 5,
    'G': 6,
    'H': 7,
}

HIDDEN_BOARD: list[list[str]] = [[' '] * 8 for _ in range(8)]
GUESS_BOARD: list[list[str]] = [[' '] * 8 for _ in range(8)]

board: list[list[str]] = GUESS_BOARD
length_board: int = len(board)

def draw_board():
    # Clears the terminal
    subprocess.run(
        ['cls'] if os.name == 'nt' else ['clear'],
        check=False,
    )
    # Print the Columns Letters
    print('    A   B   C   D   E   F   G   H')
    print('  +---+---+---+---+---+---+---+---+')

    # Print the Rows Numbers
    for i, row in enumerate(board):
        print(f'{i + 1} | ' + ' | '.join(row) + ' |')
        print('  +---+---+---+---+---+---+---+---+')
    print() # Just for the newline char :P


def update_board() -> None:
    while True:
        # Asks user for the row letter
        letter: str = str(input("What'll be the letter?\n> ").upper())
        if not letter.isalpha():
            print("[!] >>> Invalid input. Please enter a letter\n")
            continue
        elif letter not in letters_to_numbers:
            print("[!] >>> Invalid Position.")
            print(f"This is a {length_board}x{length_board} board")
            continue

        try:
            # Asks user for the line number
            number = int(input("What'll be the number?\n> "))
        except ValueError:
            print("[!] >>> Invalid input. Please enter a number.\n")
            continue
        if (number < 1):
            print("[!] >>> Invalid Position.")
            print("Number cannot be negative")
            continue
        elif (number > length_board):
            print("[!] >>> Invalid Position.")
            print(f"This is a {length_board}x{length_board} board")
            continue

        column = letters_to_numbers[letter]

        # Checks if square is occupied
        if (board[number - 1][column]) != " ":
            print("[!] >>> Square already played!\n")
            continue

        board[number - 1][column] = 'S'
        break
