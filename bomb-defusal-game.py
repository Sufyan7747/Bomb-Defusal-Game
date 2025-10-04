import random

grid = [[" " for _ in range(5)] for _ in range(5)]
x_row = random.randint(0, 4)
x_column = random.randint(0, 4)
grid[x_row][x_column] = "X"

p_row = 0
p_column = 0
found = False
moves = 0

print("Find the bomb to defuse it.")

while not found and moves < 10:
    valid = False
    print("You are at (", p_row + 1, ",", p_column + 1, "), where do you want to move: ")
    direction = input(" ").lower()

    if direction != "moves":
        moves += 1

    match direction:
        case "right":
            col = p_column + 1
            if col > 4:
                print("Invalid move.")
            else:
                p_column = col
                valid = True
        case "left":
            col = p_column - 1
            if col < 0:
                print("Invalid move.")
            else:
                p_column = col
                valid = True
        case "up":
            row = p_row - 1
            if row < 0:
                print("Invalid move.")
            else:
                p_row = row
                valid = True
        case "down":
            row = p_row + 1
            if row > 4:
                print("Invalid move.")
            else:
                p_row = row
                valid = True
        case "moves":
            print("You have used", moves, "moves.")
        case _:
            print("Invalid input.")

    if p_row == x_row and p_column == x_column:
        found = True

if found:
    print("You found and defused the bomb! You won in", moves, "moves.")
else:
    print("Moves finished. The bomb has detonated. You lost.")
