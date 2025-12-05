


file = 'input01.txt' 
#file = 'sample01.txt' 

def parse_input():
    with open(file) as f: 
        lines = f.readlines() 

    return lines 


def new_position(start, move):
    direction = {'L': -1, 'R': 1} 
    move = move.strip()
    direction_of_turn = direction[move[0]] 
    positions_moved = int(move[1:])
    end_position = (start + direction_of_turn * positions_moved)%100 
    if start * end_position < 0: 
        return end_position, number_of_steps // 100 

    return end_position, 0 


def new_position_long(start, move): 
    direction = {'L': -1, 'R': 1} 
    move = move.strip() 
    direction_of_turn = direction[move[0]]
    positions_moved = int(move[1:]) 
    if direction_of_turn == 1: 
        linear_wheel = list(range(0,100)) * 100  
    else: 
        linear_wheel = list(range(99, -1, -1)) * 100 

    start_index = linear_wheel.index(start) 
    linear_wheel = linear_wheel[start_index:] 
    zero_count = 0 

    for i in range(1, positions_moved): 
        if linear_wheel[i] == 0:
            zero_count += 1 
    return linear_wheel[positions_moved], zero_count 
        



if __name__ == '__main__': 
    lines = parse_input() 
    start = 50
    print(f"The dial start by pointing at {start}")
    zero_count = 0 
    for line in lines: 
        start, zero_passes = new_position_long(start, line) 
        print(f"The dial is rotated {line.strip()} to point at {start}", end='')
        if start == 0:
            zero_count += 1
        zero_count += zero_passes 
        if zero_passes: 
            print(f"; during this rotation, it points at 0, {zero_passes}")
        else:
            print(".")
    print(zero_count) 

