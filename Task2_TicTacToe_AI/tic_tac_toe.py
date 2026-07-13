import math

board = [" "]*9

def display():

    print()

    for i in range(0,9,3):
        print(board[i],"|",board[i+1],"|",board[i+2])
        if i!=6:
            print("--+---+--")

def winner(player):

    wins=[
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    return any(all(board[i]==player for i in line) for line in wins)

def spaces():
    return [i for i,v in enumerate(board) if v==" "]

def minimax(is_ai):

    if winner("O"):
        return 1

    if winner("X"):
        return -1

    if not spaces():
        return 0

    if is_ai:

        best=-math.inf

        for move in spaces():

            board[move]="O"
            score=minimax(False)
            board[move]=" "
            best=max(best,score)

        return best

    else:

        best=math.inf

        for move in spaces():

            board[move]="X"
            score=minimax(True)
            board[move]=" "
            best=min(best,score)

        return best

def ai_move():

    best_score=-math.inf
    best_move=None

    for move in spaces():

        board[move]="O"

        score=minimax(False)

        board[move]=" "

        if score>best_score:
            best_score=score
            best_move=move

    board[best_move]="O"

while True:

    display()

    pos=int(input("Choose position (1-9): "))-1

    if board[pos]!=" ":
        print("Invalid move")
        continue

    board[pos]="X"

    if winner("X"):
        display()
        print("You Win!")
        break

    if not spaces():
        display()
        print("Draw")
        break

    ai_move()

    if winner("O"):
        display()
        print("AI Wins!")
        break

    if not spaces():
        display()
        print("Draw")
        break
