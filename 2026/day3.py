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
        

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    # part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
