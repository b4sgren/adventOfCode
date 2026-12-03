import sys


def part1(filename):
    with open(filename, 'r') as f:
        data = f.readlines()
    sequence = list(data[0][:-1])

    order = ['r', 'o', 'y', 'g', 'b', 'v']
    order_index_map = {}
    for i, char in enumerate(order):
        order_index_map[char] = i

    num_steps = 0
    current_waypoint = 'r'
    for waypoint in sequence:
        diff = order_index_map[waypoint] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order) 

        num_steps += diff
        current_waypoint = waypoint

    print(num_steps)
    
        
def part2(filename):
    with open(filename, 'r') as f:
        data = f.readlines()
    sequence = list(data[0][:-1])

    order = ['r', 'o', 'y', 'g', 'b', 'v']
    order_index_map = {}
    sequence_count_map = {}
    for i, char in enumerate(order):
        order_index_map[char] = i
        sequence_count_map[char] = sequence.count(char)

    print(sequence_count_map)

    current_waypoint = 'r'
    num_steps = 0
    if sequence_count_map['r'] > 0:
        num_steps += sequence_count_map['r'] * 6
        current_waypoint = 'r'
    if sequence_count_map['v'] > 0:
        diff = order_index_map['v'] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order)
        num_steps += diff
        num_steps += (sequence_count_map['v']-1) * 6
        current_waypoint = 'v'
    if sequence_count_map['b'] > 0:
        diff = order_index_map['b'] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order)
        num_steps += diff
        num_steps += (sequence_count_map['b']-1) * 6
        current_waypoint = 'b'
    if sequence_count_map['g'] > 0:
        diff = order_index_map['g'] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order)
        num_steps += diff
        num_steps += (sequence_count_map['g']-1) * 6
        current_waypoint = 'g'
    if sequence_count_map['y'] > 0:
        diff = order_index_map['y'] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order)
        num_steps += diff
        num_steps += (sequence_count_map['y']-1) * 6
        current_waypoint = 'y'
    if sequence_count_map['o'] > 0:
        diff = order_index_map['o'] - order_index_map[current_waypoint]
        if diff < 1:
            diff += len(order)
        num_steps += diff
        num_steps += (sequence_count_map['o']-1) * 6
        current_waypoint = 'o'

    print(num_steps)

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
