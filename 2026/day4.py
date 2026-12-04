import sys
from copy import deepcopy as copy

def findMinInstructions(sequence):
    min_instructions = len(sequence)
    for instructions in range(min_instructions-1, 0, -1):
        sub_sequence = sequence[:instructions]
        if len(sub_sequence) < 1:
            continue
        id = instructions

        temp_sequence = copy(sub_sequence)
        sub_sequence_id = 0
        is_valid = True
        while id < len(sequence):
            if temp_sequence[sub_sequence_id] == '?':
                temp_sequence[sub_sequence_id] = sequence[id]
            if temp_sequence[sub_sequence_id] != sequence[id] and sequence[id] != '?':
                is_valid = False
                break
            id += 1
            sub_sequence_id = (sub_sequence_id + 1) % len(sub_sequence)
        if is_valid:
            min_instructions = len(sub_sequence)
        
    return min_instructions

def part1(filename):
    with open(filename, 'r') as f:
        data = f.readlines()

    num_instructions = 0
    for sequence in data:
        sequence = list(sequence)[:-1]
        min_instructions = findMinInstructions(sequence)
        num_instructions += min_instructions

    print("Total: ", num_instructions)

    
def part2(filename):
    with open(filename, 'r') as f:
        data = f.readlines()
    sequence = []
    for line in data:
        sequence.extend(list(line)[:-1])

    num_instructions = findMinInstructions(sequence)
    print("Total: ", num_instructions)

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
