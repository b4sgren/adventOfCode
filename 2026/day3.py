import sys

def part1(filename):
    with open(filename, 'r') as f:
        data = f.readlines()
    map = []
    for line in data:
        split_line = line.split('\n')
        map.append(list(split_line[0]))

    num_rows = len(map)
    num_cols = len(map[0])
    num_squares = 0
    for row, line in enumerate(map):
        diff_r = num_rows - row
        for col, terrain in enumerate(line):
            if terrain == '.':
                continue
            diff_c = num_cols - col
            for i in range(1, min(diff_r, diff_c)):
                if terrain == map[row][col+i] and terrain == map[row+i][col] and terrain == map[row+i][col+i]:
                    num_squares += 1

    print(num_squares)
        

def part2(filename):
    with open(filename, 'r') as f:
        data = f.readlines()
    map = []
    for line in data:
        split_line = line.split('\n')
        map.append(list(split_line[0]))

    num_rows = len(map)
    num_cols = len(map[0])
    num_squares = 0
    for row, line in enumerate(map):
        diff_r = num_rows - row
        for col, terrain in enumerate(line):
            if terrain == '.':
                continue
            diff_c = num_cols - col
            for i in range(1, min(diff_r, diff_c)):
                # Grid aligned squares
                if terrain == map[row][col+i] and terrain == map[row+i][col] and terrain == map[row+i][col+i]:
                    num_squares += 1
            # Non-grid aligned squares
            for i in range(2, num_rows): # these bounds don't work for the rotated squares. maybel cols-1 if not square
                for j in range(1, i):
                    r1 = row + j
                    c1 = col + (i-j)
                    r2 = r1 + (i-j)
                    c2 = c1 - j
                    r3 = row + (i-j)
                    c3 = col - j
                    if r1 < 0 or c1 < 0 or r2 < 0 or c2 < 0 or r3 < 0 or c3 < 0:
                        continue
                    if r1 >= num_rows or c1 >= num_cols or r2 >= num_rows or c2 >= num_cols or r3 >= num_rows or c3 >= num_cols:
                        continue
                    if terrain == map[r1][c1] and terrain == map[r2][c2] and terrain == map[r3][c3]:
                        num_squares += 1

    print(num_squares)

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
