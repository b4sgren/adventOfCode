import sys

def calculateNumber(button_sequence):
    str_num = "0"
    num = int(0)
    for button in button_sequence:
        if len(button) == 3:
            num = int(10)*num + int(button[1])
            str_num = str(num)
        elif '*' in button:
            num *= int(button[2])
            str_num = str(num)
        elif '/' in button:
            num = num // int(button[2])
            str_num = str(num)
        elif "->" in button:
            str_num = str_num.replace(button[1], button[4])
            num = int(str_num)
        elif "oct" in button:
            str_num = oct(num)[2:]
            num = int(str_num)
        elif "bksp" in button:
            str_num = str_num[:-1]
            if len(str_num) < 1:
                str_num = "0"
            num = int(str_num)
        else:
            print(f"Invalid operation: {button}")

    return num
    

def part1(filename):
    with open(filename, 'r') as f:
        data = f.readlines()[0]

    buttons = data.split()
    print(buttons)

    reachable_numbers = {}
    numbers = []
    total = 0
    for i in range(len(buttons)):
        button1 = buttons[i]
        num = calculateNumber([button1])
        if num not in numbers:
            total += num
            reachable_numbers[(button1)] = num
            numbers.append(num)
        for j in range(len(buttons)):
            button2 = buttons[j]
            num = calculateNumber([button1, button2])
            if num not in numbers:
                total += num
                reachable_numbers[(button1, button2)] = num
                numbers.append(num)
            for k in range(len(buttons)):
                button3 = buttons[k]
                num = calculateNumber([button1, button2, button3])
                if num not in numbers:
                    total += num
                    reachable_numbers[(button1, button2, button3)] = num
                    numbers.append(num)

    # for item in reachable_numbers.items():
    #     print(item)
    print(f"Total: {total}")
                

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    # part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
