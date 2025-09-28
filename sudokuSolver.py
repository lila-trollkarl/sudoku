import random
import copy


m = [ 
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,3],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0]
     ]

n = [
    [5,0,0,0,7,0,0,0,9],
    [0,2,0,0,0,0,6,0,0],
    [0,0,8,4,0,9,0,0,0],
    [0,0,3,0,0,0,5,0,0],
    [0,6,0,0,1,0,0,9,0],
    [0,0,9,0,0,0,8,0,0],
    [0,0,0,1,0,7,4,0,0],
    [0,0,5,0,0,0,0,1,0],
    [1,0,0,0,9,0,0,0,7]
]

solution_count = 0


# checks if a given number is valid at a given position
def is_valid(mat,x, pos):
    row, col = pos
    # kollar rad
    if x in mat[row]:
        return False
    # kollar kolumn
    for i in range(9):
        
        if mat[i][col] == x:
            return False
    # kollar "boxen"
    r = 3 * int(row/3)
    c = 3 * int(col/3)
    for i in range(r, r+3):
        for j in range(c, c+3):
            if mat[i][j] == x:
                return False
    return True


# finds the next empty cell in order
def nextEmpty(m):
    for row in range(9):
        for col in range(9):
            if m[row][col] == 0:
                return row, col
    return None


# solves sudoku using backtracking
def solveSudoku(m):
    global solution_count
    cell = nextEmpty(m)
    if not cell:
        solution_count += 1
        if solution_count > 1:
            return True
        return False
    row, col = cell

    for num in range(1,10):
        if is_valid(m,num,cell):
            m[row][col] = num
            if solveSudoku(m):
                return True
        m[row][col] = 0
    return False

# fills a given board
def fill_board(board):
    cell = nextEmpty(board)
    if not cell:
        return True

    row, col = cell

    nums = list(range(1, 10))
    random.shuffle(nums)

    for n in nums:
        if is_valid(board, n, cell):
            board[row][col] = n
            if fill_board(board):
                return True
            board[row][col] = 0

    return False


# generates a full board
def generate_full_board():
    board = [[0 for x in range(9)] for x in range(9)]
    fill_board(board)
    return board
    
# generate a solvable sudoku puzzle
def generate_puzzle():
    puzzle = generate_full_board()
    n = random.randint(31, 51)
    for x in range(n):
        r = random.randint(0, 8)
        c = random.randint(0, 8)
        t = puzzle[r][c]
        puzzle[r][c] = 0
        global solution_count
        solution_count = 0
        test_copy = copy.deepcopy(puzzle)
        solveSudoku(test_copy)
        if solution_count > 1:
            puzzle[r][c] = t
    return puzzle



#print(n)
#print(solveSudoku(n))
#print(n)
#print(solveSudoku(m))
#print(solution_count)
mx = generate_puzzle()
print(mx)
print(solveSudoku(mx))
