# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from typing import List, Set, Tuple, Dict
from utils import read_file, set_print, print, bprint

triplet_memory = {}
memory = {}
visited_values = set()

def press_button(current_value: int, button: str) -> int:
    if (current_value, button) in memory:
        return memory[(current_value, button)]
    
    if button == "[bksp]":
        if current_value > 10:
            return int(str(current_value)[:-1])
        return current_value
    
    if button == "[oct]":
        return int(oct(current_value)[2:])
    
    if button[2] == "-":
        left: str = button[1]
        right: str = button[4]
        
        return int(str(current_value).replace(left, right))
    
    if button[1] == "*":
        return current_value * int(button[2])

    if button[1] == "/":
        return int(current_value / float(button[2]))
    
    if current_value == 0:
        return int(button[1])
    
    next_value = int(str(current_value) + button[1])
    
    memory[(current_value, button)] = next_value
    
    return next_value

def get_valid_starts(buttons: list[str]) -> list[str]:
    valid_buttons: list[str] = []
    
    for button in buttons:
        if button[0] == "[" and button[2] == "]":
            valid_buttons.append(button)
            
        if button[1] == "0" and button[2] == "-":
            valid_buttons.append(button)
            
    return valid_buttons + ["[0]"]

def press_triple(valid_start: int, button_i: str, button_j: str) -> Set[int]:
    values: Set[int] = set()
    
    ij_triple = (valid_start, button_i, button_j)
    if ij_triple in triplet_memory:
        values.add(triplet_memory[ij_triple])
    else:
        ij_value = press_button(
            press_button(valid_start, button_i), 
        button_j)
        values.add(ij_value)
        triplet_memory[ij_triple] = ij_value
    
    ji_triple= (valid_start, button_j, button_i)
    if ji_triple in triplet_memory:
        values.add(triplet_memory[ji_triple])
    else:
        ji_value = press_button(
            press_button(valid_start, button_j), 
        button_i)
        values.add(ji_value)
        triplet_memory[ji_triple] = ji_value
    
    return values

def check_all_visited(buttons: list[str]):
    flag = False
    
    visited_values_list = list(visited_values)
    
    for value in visited_values_list:
        if press_all(value, buttons):
            flag = True
    
    if flag:
        check_all_visited(buttons)

def press_all(start_value: int, buttons: list[str]) -> bool:
    flag = False
    
    for button in buttons:
        next_value = press_button(start_value, button)
        
        if next_value not in visited_values and next_value < 10000:
            visited_values.add(next_value)
            flag = True
    
    return flag
    
def solve_1(filename: str) -> int:
    total: int = 0
    
    buttons = read_file(filename, " ")
    
    all_possible_values: Set[int] = set()
    all_possible_values.add(0)
    
    num_buttons = len(buttons)
    
    valid_starts = get_valid_starts(buttons)
    
    for valid_start in valid_starts:
        valid_value = press_button(0, valid_start)
        for i in range(num_buttons):
            for j in range(i, num_buttons):
                values = press_triple(valid_value, buttons[i], buttons[j])
                all_possible_values.update(values)

    for possible_value in all_possible_values:
        total += possible_value
    
    bprint(f"1. Total of all possible values: {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    buttons = read_file(filename, " ")
    
    visited_values.add(0)
    
    num_buttons = len(buttons)
    
    valid_starts = get_valid_starts(buttons)
    
    for valid_start in valid_starts:
        start_value = press_button(0, valid_start)
        visited_values.add(start_value)

    check_all_visited(buttons)
    
    for visited_value in visited_values:
        total += visited_value
    
    bprint(f"2. Total of all possible values: {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_5.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_5.csv")