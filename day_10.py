# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from collections import deque
from functools import reduce
from math import inf
from typing import Tuple
from utils import read_file, set_print, print, bprint, Point

import numpy as np
from scipy.optimize import linear_sum_assignment

class Region:
    def __init__(self, data: str):
        self.grid = data.split("\n")
        self.shape = (len(self.grid), len(self.grid[0]))
        robots: list[Point] = []
        shelters: list[Point] = []
        
        for y in range(self.shape[0]):
            for x in range(self.shape[1]):
                point = Point(x, y)
                
                if self.at(point) == "@":
                    robots.append(point)
                elif self.at(point) == "S":
                    shelters.append(point)
        
        self.robots = robots
        self.shelters = shelters
    
    def at(self, point: Point) -> str:
        if point.x < 0 or point.y < 0 or point.x >= self.shape[1] or point.y >= self.shape[0]:
            return "#"

        return self.grid[point.y][point.x]
    
    def shortest_paths_from(self, start: Point) -> dict[Point, int]:
        queue = deque([start])
        distances = {start: 0}
        
        while queue:
            current = queue.popleft()
            
            for neighbour in current.adjacent():
                if neighbour in distances:
                    continue
                
                if self.at(neighbour) == "#":
                    continue

                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)
        
        return distances

    def fewest_instructions(self) -> int:
        num_robots = len(self.robots)
        num_shelters = len(self.shelters)
    
        if num_robots == 0:
            return 0
    
        if num_robots > num_shelters:
            return -1
        
        costs = np.full((num_robots, num_shelters), inf)
        
        for robot_idx, robot in enumerate(self.robots):
            distances = self.shortest_paths_from(robot)
            
            for shelter_idx, shelter in enumerate(self.shelters):
                costs[robot_idx, shelter_idx] = distances.get(
                    shelter, inf
                )
        
        try:
            rows, cols = linear_sum_assignment(costs)
        except ValueError:
            return -1
        
        return int(costs[rows, cols].sum())

def solve_1(filename: str) -> int:
    data = read_file(filename, "\n\n")
    
    regions: list[Region] = [Region(datum) for datum in data]
    
    min_costs: list[int] = [region.fewest_instructions() for region in regions]
    
    product = 1
    
    for cost in min_costs:
        product *= cost
    
    bprint(f"1. Product of all minimum costs : {product}")
    return product

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    bprint(f"2. Total : {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_10.csv")

    # solve_2("./input/test.csv")
    # solve_2("./input/day_10.csv")