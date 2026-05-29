import math
import random
import copy

ROWS = 4
COLS = 4
EMPTY = " "
AI = "X"
PLAYER = "O"

# -------------------------
# Board Functions
# -------------------------

def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]

def print_board(board):
    for row in board:
        print("|".join(row))
    print("-" * 8)

def valid_moves(board):
    moves = []
    for c in range(COLS):
        if board[0][c] == EMPTY:
            moves.append(c)
    return moves

def make_move(board, col, piece):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            board[r][col] = piece
            return

# -------------------------
# Win Check
# -------------------------

def check_win(board, piece):

    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 2):
            if board[r][c] == piece and \
               board[r][c+1] == piece and \
               board[r][c+2] == piece:
                return True

    # Vertical
    for c in range(COLS):
        for r in range(ROWS - 2):
            if board[r][c] == piece and \
               board[r+1][c] == piece and \
               board[r+2][c] == piece:
                return True

    # Diagonal
    for r in range(ROWS - 2):
        for c in range(COLS - 2):
            if board[r][c] == piece and \
               board[r+1][c+1] == piece and \
               board[r+2][c+2] == piece:
                return True

    for r in range(2, ROWS):
        for c in range(COLS - 2):
            if board[r][c] == piece and \
               board[r-1][c+1] == piece and \
               board[r-2][c+2] == piece:
                return True

    return False

def evaluate(board):
    if check_win(board, AI):
        return 100
    if check_win(board, PLAYER):
        return -100
    return 0

# -------------------------
# Minimax
# -------------------------

def minimax(board, depth, maximizing):

    score = evaluate(board)

    if depth == 0 or score != 0:
        return score

    if maximizing:
        best = -math.inf

        for col in valid_moves(board):
            temp = copy.deepcopy(board)
            make_move(temp, col, AI)

            best = max(
                best,
                minimax(temp, depth-1, False)
            )

        return best

    else:
        best = math.inf

        for col in valid_moves(board):
            temp = copy.deepcopy(board)
            make_move(temp, col, PLAYER)

            best = min(
                best,
                minimax(temp, depth-1, True)
            )

        return best

# -------------------------
# Alpha Beta
# -------------------------

def alphabeta(board, depth, alpha, beta, maximizing):

    score = evaluate(board)

    if depth == 0 or score != 0:
        return score

    if maximizing:

        value = -math.inf

        for col in valid_moves(board):

            temp = copy.deepcopy(board)
            make_move(temp, col, AI)

            value = max(
                value,
                alphabeta(temp,
                          depth-1,
                          alpha,
                          beta,
                          False)
            )

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:

        value = math.inf

        for col in valid_moves(board):

            temp = copy.deepcopy(board)
            make_move(temp, col, PLAYER)

            value = min(
                value,
                alphabeta(temp,
                          depth-1,
                          alpha,
                          beta,
                          True)
            )

            beta = min(beta, value)

            if alpha >= beta:
                break

        return value

# -------------------------
# Heuristic Alpha Beta
# -------------------------

def heuristic(board):

    score = 0

    center = COLS // 2

    for r in range(ROWS):
        if board[r][center] == AI:
            score += 2

        if board[r][center] == PLAYER:
            score -= 2

    return score

def heuristic_ab(board, depth, alpha, beta, maximizing):

    if depth == 0:
        return heuristic(board)

    score = evaluate(board)

    if score != 0:
        return score

    if maximizing:

        value = -math.inf

        for col in valid_moves(board):

            temp = copy.deepcopy(board)
            make_move(temp, col, AI)

            value = max(
                value,
                heuristic_ab(temp,
                             depth-1,
                             alpha,
                             beta,
                             False)
            )

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:

        value = math.inf

        for col in valid_moves(board):

            temp = copy.deepcopy(board)
            make_move(temp, col, PLAYER)

            value = min(
                value,
                heuristic_ab(temp,
                             depth-1,
                             alpha,
                             beta,
                             True)
            )

            beta = min(beta, value)

            if alpha >= beta:
                break

        return value

# -------------------------
# MCTS (Simple Version)
# -------------------------

def mcts(board, simulations=100):

    best_col = None
    best_score = -1

    for col in valid_moves(board):

        wins = 0

        for _ in range(simulations):

            temp = copy.deepcopy(board)
            make_move(temp, col, AI)

            if check_win(temp, AI):
                wins += 1

        if wins > best_score:
            best_score = wins
            best_col = col

    return best_col

# -------------------------
# Test Case
# -------------------------

board = create_board()

make_move(board, 0, AI)
make_move(board, 1, AI)

print("Current Board:")
print_board(board)

print("Minimax Score:",
      minimax(board, 3, True))

print("Alpha Beta Score:",
      alphabeta(board, 3,
                -math.inf,
                math.inf,
                True))

print("Heuristic Alpha Beta Score:",
      heuristic_ab(board, 3,
                   -math.inf,
                   math.inf,
                   True))

print("MCTS Best Move:",
      mcts(board))