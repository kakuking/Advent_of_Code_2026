# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from math import sqrt, floor, isqrt, ceil
from utils import read_file, set_print, print, bprint

def find_iteration_idx_in(seed_length: int, idx: int) -> int:
    effective_idx: float = float(idx) + 1.0
    determinant: float = 1.0 + 8.0 * (effective_idx - float(seed_length))
    numerator = -1.0 + sqrt(determinant)
    
    iteration = ceil(numerator / 2.0)
    
    return iteration

def find_initial_idx_of(seed_length: int, cur_idx: int) -> int:
    if cur_idx < seed_length:
        return cur_idx

    n = find_iteration_idx_in(seed_length, cur_idx)
    last_idx_at_iteration: int = seed_length + int(n * (n+1) / 2) - 1
    delta_from_end = last_idx_at_iteration - cur_idx    
    previous_idx = n + delta_from_end - 1
    
    return find_initial_idx_of(seed_length, previous_idx)

def find_password(seed: str, password_start: int, password_length: int) -> str:
    seed_length: int = len(seed)
    password: str = ""

    for delta in range(password_length):
        cur_idx: int = password_start + delta - 1
        initial_idx = find_initial_idx_of(seed_length, cur_idx)
        
        password = password + seed[initial_idx]

    return password

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")

    seed = data[0].split(": ")[1]
    password_start = int(data[1].split(": ")[1])
    password_length = int(data[2].split(": ")[1])
    
    password = find_password(seed, password_start, password_length)
    
    bprint(f"1. Password is : {password}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    seed = data[0].split(": ")[1]
    password_start = int(data[1].split(": ")[1]) + 100000000000000
    password_length = int(data[2].split(": ")[1])
    
    password = find_password(seed, password_start, password_length)
    
    bprint(f"2. Password is : {password}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_8.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_8.csv")