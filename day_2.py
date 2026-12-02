# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from utils import read_file, set_print, print, bprint

def optimize_for_distance(cur_position: int, positions: list[int]) -> list[int]:
    if len(positions) <= 1:
        return positions
    
    longest_position = [(cur_position - x)%6 for x in range(6)]
    
    # print(f"Cur pos: {cur_position}, Longest position ordering: {longest_position}")
    
    sorted_positions = sorted(positions, key=lambda position: longest_position.index(position))
    
    next_pos = sorted_positions[0]
    num_next_pos = sorted_positions.count(next_pos)
    next_positions = sorted_positions[num_next_pos:]
    
    return [next_pos]*num_next_pos + optimize_for_distance(next_pos, next_positions)

def solve_1(filename: str) -> int:
    total: int = 0
    data: list[str] = list(read_file(filename, "")[0])
    
    # roygbv
    letter_to_position: dict[str, int] = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    positions = list(map(lambda datum: letter_to_position[datum], data))
    
    cur_pos = 0
    
    for next_pos in positions:
        if next_pos > cur_pos: 
            total += next_pos - cur_pos
        elif next_pos <= cur_pos:
            total += 6 - (cur_pos) + next_pos
        
        cur_pos = next_pos
    
    bprint(f"1. Total distance : {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data: list[str] = list(read_file(filename, "")[0])
    
    # roygbv
    letter_to_position: dict[str, int] = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    positions = list(map(lambda datum: letter_to_position[datum], data))
    
    cur_pos = 0
    
    optimized_positions = optimize_for_distance(cur_pos, positions)
    
    print(f"Optimized positions: {optimized_positions}")
    
    for next_pos in optimized_positions:
        if next_pos > cur_pos: 
            total += next_pos - cur_pos
        elif next_pos <= cur_pos:
            total += 6 - (cur_pos) + next_pos
        
        cur_pos = next_pos
    
    bprint(f"2. Optimized total distance : {total}")
    return total

if __name__ == "__main__":
    set_print(False)
    # solve_1("./input/test.csv")
    # solve_1("./input/day_2.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_2.csv")