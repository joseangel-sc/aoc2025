file = 'inputs/input02.txt'
#file = 'inputs/sample02.txt' 


def get_ranges():
    with open(file) as f: 
        ranges = f.readlines()[0].strip().split(',')

    ranges = [[int(__range) for __range in _range.split('-')] for _range in ranges] 

    return ranges 


def part_one_analyze_range(_range): 
    invalid_ids = [] 
    for number in range(_range[0], _range[1] + 1): 
        number_string = str(number) 
        if len(number_string)%2 == 0: 
            middle_point = len(number_string) // 2  
            middle_first = number_string[:middle_point] 
            middle_second = number_string[middle_point:] 

            if middle_first == middle_second: 
                invalid_ids.append(number) 

    return invalid_ids 


def part_two_analyze_range(_range): 
    invalid_ids = [] 
    for number in range(_range[0], _range[1] + 1): 
        number_string = str(number) 
        for i in range(1, len(number_string) // 2  + 1): 
            mini_word = number_string[:i] 
            mini_word_count = number_string.count(mini_word) 
            if len(mini_word) == len(number_string) // mini_word_count and len(number_string)%mini_word_count  == 0 and mini_word_count > 1: 
                invalid_ids.append(number)

    return list(set(invalid_ids))


if __name__ == '__main__': 
    ranges = get_ranges() 
    ids = [] 
    for _range in ranges:
        invalid = part_two_analyze_range(_range)
        ids.extend(invalid)
        print(_range, invalid)  
    print(sum(ids))
