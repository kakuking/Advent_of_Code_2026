# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from day_5 import visited_values
from ctypes import pointer
from typing import Tuple, Dict
from utils import read_file, set_print, print, bprint, Point

import sys

sys.setrecursionlimit(100_000)

def remove_all_from_str(in_str: str, to_remove: str) -> str:
    out_str = in_str
    for char in to_remove:
        out_str = out_str.replace(char, "")
    
    return out_str

class CircuitBoard:
    def __init__(self, data: list[str]):
        self.grid: list[list[str]] = [list(line) for line in data]
        self.shape: Tuple[int, int] = (len(self.grid), len(self.grid[0]))
        self.area = sum(
            cell != "#" for row in self.grid for cell in row
        )
    
    def at(self, point: Point, visited: Dict[Point, str]={}) -> str:
        if point in visited:
            return visited[point]

        if point.x < 0 or point.y < 0 or point.x >= self.shape[1] or point.y >= self.shape[0]:
            return "#"
        
        return self.grid[point.y][point.x]
    
    def update_grid(self, visited: Dict[Point, str]):
        for point, value in visited.items():
            self.set_at(point, value)

    def set_at(self, point: Point, value: str):
        if point.x < 0 or point.y < 0 or point.x >= self.shape[1] or point.y >= self.shape[0]:
            print(f"Setting out of bounds index: {point}")
            return 
        
        self.grid[point.y][point.x] = value
    
    def find_print_time_at(self, point: Point) -> int:
        base_times: dict[str, int] = {
            "#": 0,
            ".": 0,
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13, 
        }

        trace = self.at(point)
        
        position_factor = 1 + 1000 * point.x + 1 * point.y
        print_time = base_times[trace] * position_factor
        
        # print(f"print time at {point} ({trace}) -> {print_time}")
        
        return print_time
    
    # Return False if a change was made to grid
    def deduce_at_point(self, point: Point, visited: Dict[Point, str]={}) -> str:
        if self.at(point, visited) != ".":
            return self.at(point, visited)
        possible = "-|F7LJ"
        
        # HAS to go up, cant be F or 7 or -
        if self.at(point.up(), visited) in "|F7":
            possible = remove_all_from_str(possible, "F7-")
            
        # HAS to go down, cant be L or J or -
        if self.at(point.down(), visited) in "|LJ":
            possible = remove_all_from_str(possible, "LJ-")

        # HAS to go left, cant be F or L or |
        if self.at(point.left(), visited) in "-FL":
            possible = remove_all_from_str(possible, "FL|")
        
        # HAS to go right, cant be | or J or 7
        if self.at(point.right(), visited) in "-J7":
            possible = remove_all_from_str(possible, "J7|")
        
        # CANT go up, cant be L or J or |
        if self.at(point.up(), visited) in "#LJ-":
            possible = remove_all_from_str(possible, "LJ|")
        
        # CANT go dow, cant be F or 7 or |
        if self.at(point.down(), visited) in "#F7-":
            possible = remove_all_from_str(possible, "F7|")
        
        # CANT go left, cant be 7 of J or -
        if self.at(point.left(), visited) in "#J7|":
            possible = remove_all_from_str(possible, "7J-")
        
        # CANT go right, cant be F of L or -
        if self.at(point.right(), visited) in "#FL|":
            possible = remove_all_from_str(possible, "FL-")
        
        return possible
    
    def deduce_all(self):
        max_y = self.shape[0]
        max_x = self.shape[1]
        
        while True:
            flag = True
            for y in range(max_y):
                for x in range(max_x):
                    point = Point(x, y)
                    
                    possible = self.deduce_at_point(point)
                    
                    if len(possible) == 1 and self.at(point) == ".":
                        self.set_at(point, possible)
                        flag = False
                    # print(f"Deducing {point}")
                    # if not self.deduce_at_point(point):
                    #     flag = False
                
            if flag:
                break
        
    def find_print_time(self) -> int:
        max_y = self.shape[0]
        max_x = self.shape[1]
        
        total_print_time = 0
        
        for y in range(max_y):
            for x in range(max_x):
                point = Point(x, y)

                total_print_time += self.find_print_time_at(point)
                
        return total_print_time
    
    def next_possible_positions(self, point: Point, visited: Dict[Point, str]={}) -> list[Point]:
        trace = self.at(point, visited)
        
        if trace in ".#":
            return []
        
        possibles: list[Point] = []
        if trace == "|":
            possibles = [point.up(), point.down()]
        elif trace == "-":
            possibles = [point.left(), point.right()]
        elif trace == "F":
            possibles = [point.right(), point.down()]
        elif trace == "7":
            possibles = [point.left(), point.down()]
        elif trace == "L":
            possibles = [point.up(), point.right()]
        elif trace == "J":
            possibles = [point.up(), point.left()]
            
        return possibles
    
    # Returns true if a circuit that takes over the entire grid is found
    def complete_circuit(self, point: Point, visited: Dict[Point, str]={}) -> bool:
        if self.at(point, visited) == "#":
            return False
        
        print(f"Visited: {len(visited)} / {self.area}")
        
        possible_values = self.deduce_at_point(point, visited)

        for possible_value in possible_values:
            visited[point] = possible_value

            possible_next_positions = self.next_possible_positions(point, visited)

            for possible_next_position in possible_next_positions:
                if possible_next_position in visited:
                    if possible_next_position == Point(0,0) and len(visited) == self.area:
                        self.update_grid(visited)
                        return True
                    continue
                
                if self.complete_circuit(possible_next_position, visited):
                    return True
            
            del visited[point]
        
        return False
    
    def print(self):
        for row in self.grid:
            print(row)

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    circuit_board = CircuitBoard(data)
    
    circuit_board.deduce_all()
    
    total = circuit_board.find_print_time()
    
    bprint(f"1. Total print time: {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    circuit_board = CircuitBoard(data)
    
    circuit_board.deduce_all()
    
    completed_circuit = circuit_board.complete_circuit(Point(0, 0))
    
    print(f"Completed circuit: {completed_circuit}")

    # circuit_board.print()
    
    total = circuit_board.find_print_time()
    
    bprint(f"2. Total print time: {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    # solve_1("./input/day_9.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_9.csv")