
board = [' ' for i in range(9)]

def display():
    for i in range(0, 9, 3):
        print(board[i], '|', board[i+1], '|', board[i+2])
        if i < 6:
            print("---------")

def check_win(p):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for w in wins:
        if all(board[i] == p for i in w):
            return True
    return False

def bot_move(p, opp):
    # Win if possible
    for i in range(9):
        if board[i] == ' ':
            board[i] = p
            if check_win(p):
                return
            board[i] = ' '

    # Block opponent's winning move
    for i in range(9):
        if board[i] == ' ':
            board[i] = opp
            if check_win(opp):
                board[i] = p
                return
            board[i] = ' '

    # Take centre
    if board[4] == ' ':
        board[4] = p
        return

    # Take corner
    for i in [0, 2, 6, 8]:
        if board[i] == ' ':
            board[i] = p
            return

    # Take side
    for i in [1, 3, 5, 7]:
        if board[i] == ' ':
            board[i] = p
            return

def play(mode):
    p = 'X'

    while True:
        display()

        if mode == 1 and p == 'X':
            pos = int(input("Enter position (0-8): "))
            if pos < 0 or pos > 8 or board[pos] != ' ':
                print("Invalid move!")
                continue
            board[pos] = p
        else:
            opp = 'O' if p == 'X' else 'X'
            bot_move(p, opp)
            print("\n")
            print("Bot", p, "played")
            

        if check_win(p):
            display()
            print(p, "wins!")
            break

        if ' ' not in board:
            display()
            print("Draw!")
            break

        p = 'O' if p == 'X' else 'X'
print("\n\n")
print("1. Bot vs User")
print("2. Bot vs Bot")
mode = int(input("Choose mode: "))
play(mode)
