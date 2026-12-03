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
    
        

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    # part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
