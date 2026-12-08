# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from utils import read_file, set_print, print, bprint

def find_password(seed: str, password_start: int, password_length: int) -> str:
    password_last_idx = password_start + password_length
    current_step = 1
    current_delta = 1
    current_password = seed
    
    while len(current_password) < password_last_idx:
        repeated_letters = []
        for idx in range(current_step):
            repeated_letters.append(
                current_password[current_step - 1 + idx]
            )
        
        for repeated_letter in reversed(repeated_letters):
            current_password = current_password + repeated_letter
        
        current_step += 1

    return current_password[password_start-1:password_last_idx-1]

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
    # solve_1("./input/day_8.csv")

    solve_2("./input/test.csv")
    # solve_2("./input/day_8.csv")