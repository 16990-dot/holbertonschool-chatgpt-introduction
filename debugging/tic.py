#!/usr/bin/python3


def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board):
    lines = list(board) + list(zip(*board))
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2 - i] for i in range(3)])
    return any(a == b == c != " " for a, b, c in lines)


def read_position(name, player):
    while True:
        value = input(f"Enter {name} (0, 1, or 2) for player {player}: ").strip()
        if value in ("0", "1", "2"):
            return int(value)
        print("Invalid input. Enter 0, 1, or 2.")


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"
    print_board(board)

    while True:
        try:
            row = read_position("row", player)
            col = read_position("column", player)
        except (EOFError, KeyboardInterrupt):
            print("\nGame ended.")
            return

        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        board[row][col] = player
        print_board(board)

        if check_winner(board):
            print(f"Player {player} wins!")
            return

        if all(" " not in line for line in board):
            print("It's a draw!")
            return

        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    tic_tac_toe()
