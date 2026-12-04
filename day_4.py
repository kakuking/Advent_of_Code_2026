# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from typing import Tuple
from utils import read_file, set_print, print, bprint

def check_validity(seq: list[str], target: str) -> bool:
    seq_smaller = True if len(seq) < len(target) else False
    
    smallest_len = len(seq) if seq_smaller else len(target)
    
    for i in range(smallest_len):
        if seq[i] == "?":
            seq[i] = target[i]
            continue
        
        if target[i] == "?":
            continue

        if seq[i] != target[i]:
            return False
        
    # Target was smaller, so it is over
    if seq_smaller == False:
        return True
    
    return check_validity(seq, target[smallest_len:])
        
def find_smallest_sequence(target: str) -> Tuple[str, int]:
    if len(target) == 0:
        return ("", 0)
    
    seq = [target[0]]
    len_seq = len(seq)
    
    while check_validity(seq, target) == False:
        len_seq += 1
        seq = list(target[0:len_seq])
    
    return ("".join(seq), len_seq)

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    for datum in data:
        (seq, len_seq) = find_smallest_sequence(datum)
        
        total += len_seq
    
    bprint(f"1. Total length of all smallest sequences: {total}")
    return total

def solve_2(filename: str) -> int:
    data = read_file(filename, "\n")
    target = "".join(data)
    
    (seq, len_seq) = find_smallest_sequence(target)
    
    bprint(f"2. Length of smallest sequence of big barcode: {len_seq}")
    return len_seq

if __name__ == "__main__":
    set_print(False)
    # solve_1("./input/test.csv")
    solve_1("./input/day_4.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_4.csv")