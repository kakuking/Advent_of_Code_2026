from utils import read_file, print, set_print, bprint

from typing import Tuple
from collections import Counter

def get_sorted_counts(filename: str, descending=True) -> list[Tuple[int, int]]:
    inp_str = read_file(filename)
    ids: list[int] = [int(x) for x in inp_str]

    ids.sort()
    
    id_counts: list[tuple[int, int]] = list(Counter(ids).items())

    sorted_counts: list[Tuple[int, int]] = sorted(id_counts, key=lambda id_count: id_count[1], reverse=descending)
    
    return sorted_counts


def solve_1(filename: str) -> int:
    cag: int = 0
    descending_counts = get_sorted_counts(filename, descending=True)

    if len(descending_counts) < 3:
        print(f"TOO FEW IDS TO FIND TOP 3, NUM IDS: {len(descending_counts)}")
        return 0
    
    cag = descending_counts[0][0] * descending_counts[1][0] * descending_counts[2][0]
    
    bprint(f"1. CAG  of {filename} is {cag} !")

    return cag

def solve_2(filename: str) -> int:
    tts: int = 0
    ascending_counts = get_sorted_counts(filename, descending=False)

    if len(ascending_counts) < 3:
        print(f"TOO FEW IDS TO FIND BOTTOM 3, NUM IDS: {len(ascending_counts)}")
        return 0
    
    tts = ascending_counts[0][0] * ascending_counts[1][0] * ascending_counts[2][0]
    
    bprint(f"2. TTS  of {filename} is {tts} !")

    return tts

if __name__=="__main__":
    set_print(False)
    solve_1("./input/day_1.csv")
    solve_2("./input/day_1.csv")