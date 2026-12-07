# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from enum import Enum
from utils import read_file, set_print, print, bprint, Point

class Instruction:
    def __init__(self, data: str):
        parts = data.split("is")
        
        self.subject = parts[0].strip()
        
        self.rest_of_data = parts[1].strip()
        
        self.location = Point(0,0)

    def find_locations_of(self, known_locations: dict[str, Point], targets: list[str]) -> bool:
        for target in targets:
            if target in known_locations:
                return True

        if "at" in self.rest_of_data:
            if self.subject in known_locations:
                return True
            # print(f"is at")
            coords = self.rest_of_data.strip()[2:].split(",")
            self.location = Point(int(coords[0]), int(coords[1]))
            
            known_locations[self.subject] = self.location
            return True

        if "from" in self.rest_of_data:
            # print(f"is from")
            parts = self.rest_of_data.split(" from ")
            delta_from = parts[1].strip()
            if self.subject in known_locations and delta_from in known_locations:
                return True
            
            delta_coords = parts[0].split(",")
            delta = Point(int(delta_coords[0]), int(delta_coords[1]))

            if self.subject in known_locations and delta_from not in known_locations:
                known_locations[delta_from] = known_locations[self.subject] - delta
                return True
            elif self.subject not in known_locations and delta_from in known_locations:
                self.location = delta + known_locations[delta_from]
                known_locations[self.subject] = self.location
                return True
        
        if "between" in self.rest_of_data:
            # print(f"is between")
            parts = self.rest_of_data.split(" ")
            id_1 = parts[-3].strip()
            id_2 = parts[-1].strip()
            
            if self.subject in known_locations and id_1 in known_locations and id_2 in known_locations:
                return True
            elif self.subject not in known_locations and id_1 in known_locations and id_2 in known_locations:
                location_1 = known_locations[id_1]
                location_2 = known_locations[id_2]
                
                loc_temp = (location_1 + location_2)
                self.location = Point(int(loc_temp.x/2), int(loc_temp.y/2))
                
                known_locations[self.subject] = self.location
                return True
            elif self.subject in known_locations and id_1 not in known_locations and id_2 in known_locations:
                location_0 = known_locations[self.subject]
                location_2 = known_locations[id_2]
                
                location_1 = location_0 * 2 - location_2
                
                known_locations[id_1] = location_1
                return True
            elif self.subject in known_locations and id_1 in known_locations and id_2 not in known_locations:
                location_0 = known_locations[self.subject]
                location_1 = known_locations[id_1]
                
                location_2 = location_0 * 2 - location_1
                
                known_locations[id_2] = location_2
                return True
        
        return False

def find_locations_of(data: list[str], targets: list[str]) -> dict[str, Point]:
    known_locations: dict[str, Point] = {}
    
    instructions: list[Instruction] = [Instruction(line) for line in data]
    
    next_idxs = range(len(instructions))
    while True:
        flag = False
        instructions = [instructions[i] for i in next_idxs]
        print(f"num instrs: {len(instructions)}")
        next_idxs = []
        for idx, instruction in enumerate(instructions):
            if not instruction.find_locations_of(known_locations, targets):
                flag = True
                next_idxs.append(idx)
        
        if flag == False:
            break
    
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
    
    bprint(f"1. Location of X : {x_location}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_7.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_7.csv")