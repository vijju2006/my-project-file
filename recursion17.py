def is_safe(board,row,col,n):
    for i in range(row):
        if board[i]==col or abs(board[i]-col)==abs(i-row):
            return False
    return True

def solve(board,row,n):
    if row==n:
        print(board,n)
        return
    for col in range(n):
        if is_safe(board,row,col,n):
            board[row]=col
            solve(board,row+1,n)
n=int(input("enter value of n:"))
board=[0]*n
solve(board,0,n)              