# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from typing import Set
from dataclasses import dataclass
from enum import Enum
from utils import read_file, set_print, print, bprint, Point

import numpy as np

@dataclass
class Equation: 
    coefficients: dict[str, float]
    intercept: Point
    
    def get_coefficients_row(self, locations: list[str]) -> list[float]:
        row: list[float] = [0.0 for _ in  locations]
        
        for var, coeff in self.coefficients.items():
            var_idx = locations.index(var)
            
            row[var_idx] = coeff
        
        return row

class Instruction:
    def __init__(self, data: str):
        parts = data.split("is")
        
        self.subject = parts[0].strip()
        self.rest_of_data = parts[1].strip()
        

    def get_equation(self, seen_locations: list[str]) -> Equation:
        coefficients: dict[str, float] = {}
        intercept = Point(0,0)
        
        if "at" in self.rest_of_data:
            # equation is 1*ss = location
            coords = self.rest_of_data.strip()[2:].split(",")
            intercept = Point(int(coords[0]), int(coords[1]))
            
            coefficients[self.subject] = 1
            
            if self.subject not in seen_locations:
                seen_locations.append(self.subject)
            
        if "from" in self.rest_of_data:
            parts = self.rest_of_data.split(" from ")
            delta_from = parts[1].strip()
            
            delta_coords = parts[0].split(",")
            delta = Point(int(delta_coords[0]), int(delta_coords[1]))
            
            coefficients[self.subject] = 1
            coefficients[delta_from] = -1
            intercept = 1 * delta
            
            if self.subject not in seen_locations:
                seen_locations.append(self.subject)
            
            if delta_from not in seen_locations:
                seen_locations.append(delta_from)
            

        if "between" in self.rest_of_data:
            parts = self.rest_of_data.split(" ")
            id_1 = parts[-3].strip()
            id_2 = parts[-1].strip()
            
            coefficients[self.subject] = 2
            coefficients[id_1] = -1
            coefficients[id_2] = -1
            intercept = Point(0,0)
            
            for var in [self.subject, id_1, id_2]:
                if var not in seen_locations:
                    seen_locations.append(var)
        
        return Equation(coefficients, intercept)


def find_locations_of(data: list[str], targets: list[str]) -> dict[str, Point]:
    known_locations: dict[str, Point] = {}
    
    instructions: list[Instruction] = [Instruction(line) for line in data]
    seen_locations: list[str] = []
    equations: list[Equation] = []
    x_intercept: list[float] = []
    y_intercept: list[float] = []

    for instruction in instructions:
        equations.append(
            instruction.get_equation(seen_locations)
        )

    required_locations: Set[str] = set(targets)

    while True:
        prev_count = len(required_locations)
        
        for equation in equations:
            variables = set(equation.coefficients)
            
            if variables & required_locations:
                required_locations.update(variables)
        
        if len(required_locations) == prev_count:
            break
    
    equations = [eq for eq in equations if set(eq.coefficients) & required_locations]
    seen_locations = [loc for loc in seen_locations if loc in required_locations]   
    x_intercept = [eq.intercept.x for eq in equations]
    y_intercept = [eq.intercept.y for eq in equations]
    
    coeff_matrix: list[list[float]] = []
    for equation in equations:
        coeff_matrix.append(
            equation.get_coefficients_row(seen_locations)
        )
    
    a = np.array(coeff_matrix)
    x_b = np.array(x_intercept)
    y_b = np.array(y_intercept)
    
    x_locations = np.linalg.lstsq(a, x_b, rcond=None)[0]
    y_locations = np.linalg.lstsq(a, y_b, rcond=None)[0]
    
    for idx, location in enumerate(seen_locations):
        known_locations[location] = Point(
            round(x_locations[idx]), 
            round(y_locations[idx])
            )
    
    return known_locations
    
def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    all_locations = find_locations_of(data, ["SHOVEL"])
    
    shovel_location = all_locations["SHOVEL"]
    
    bprint(f"1. Location of SHOVEL : {shovel_location}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    all_locations = find_locations_of(data, ["X"])

    x_location = all_locations["X"]
    
    bprint(f"2. Location of X : {x_location}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_7.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_7.csv")