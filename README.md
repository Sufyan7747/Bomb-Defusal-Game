Find the Bomb

Find the Bomb is a simple terminal-based Python game where the player must locate and defuse a hidden bomb in a 5x5 grid within a limited number of moves. The project focuses on user input handling, control flow, and basic grid navigation.

Objective

The goal is to locate a hidden bomb by navigating a grid using directional commands. The bomb is placed at a random location, and the player has 10 moves to find and defuse it.

Gameplay Overview

The bomb is randomly hidden in a 5x5 grid.

The player starts at the top-left corner (position 1,1).

Movement options: up, down, left, right.

The command moves shows how many moves have been used.

The game ends when:

The bomb is found (win).

The player uses all 10 moves (lose).

Features

Randomized bomb placement

Input validation to prevent out-of-bounds movement

Move counter with limit

Basic text-based interface

Win/loss feedback messages

Technologies Used

Python 3

Standard library only (uses random module)

How to Run

Ensure Python 3 is installed on your system.

Clone this repository or download the code.

Open a terminal or command prompt in the project directory.

Run the script with:
'''bash
python find_the_bomb.py

Background

This project was developed while studying programming logic and control flow using Python. It is based on a logic problem inspired by an O-Level pseudocode exercise and adapted to Python as a beginner-level application.

Possible Future Enhancements

Add a visible grid with coordinates

Show player’s current position after each move

Add visual hints (e.g., proximity indicators)

Implement a replay or reset option[bomb-defusal-game.py](https://github.com/user-attachments/files/22699899/bomb-defusal-game.py)
