import sys
import numpy as np

def part1(filename):
    with open(filename, 'r') as f:
        input = f.readlines()

    data = []
    for line in input:
        temp = line.split('\n')
        data.append(int(temp[0]))

    counter = {}
    for entry in data:
        counter.setdefault(entry, 0)
        counter[entry] += 1
    
    counter_list = [[item[1], item[0]] for item in counter.items()]
    counter_list.sort(reverse=True)
    print(counter_list[0][1] * counter_list[1][1] * counter_list[2][1])


def part2(filename):
    with open(filename, 'r') as f:
        input = f.readlines()

    data = []
    for line in input:
        temp = line.split('\n')
        data.append(int(temp[0]))

    counter = {}
    for entry in data:
        counter.setdefault(entry, 0)
        counter[entry] += 1
    
    counter_list = [[item[1], item[0]] for item in counter.items()]
    counter_list.sort()
    print(counter_list[0][1] * counter_list[1][1] * counter_list[2][1])

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
