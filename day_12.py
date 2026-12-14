# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from utils import read_file, set_print, print, bprint, Point

class MundaneRoom:
    def __init__(self, room_id: str, data: list[str]):
        self.grid = data
        self.id = room_id
        self.size = (len(self.grid[0]), len(self.grid)) # Width x Height
        
        self.openings = [Point(0, 0), Point(0, 0), Point(0, 0), Point(0, 0)] #Top Right Bottom Left
        
        for idx, line in enumerate(self.grid):
            if idx == 0:
                self.openings[0] = Point(line.index("."), 0)
            
            if line[self.size[0]-1] == ".":
                self.openings[1] = Point(self.size[0]-1, idx)
            
            if idx == self.size[1] - 1:
                self.openings[2] = Point(line.index("."), self.size[1])

            if line[0] == ".":
                self.openings[3] = Point(0, idx)
        
    def at(self, point: Point) -> str:
        if point.x < 0 or point.y < 0 or point.x >= self.size[0] or point.y >= self.size[1]:
            print(f"Searching for out of bounds idx for room id: {self.id} -> {point}")
            return "#"
        
        return self.grid[point.y][point.x]
    
    

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    bprint(f"1. Total : {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    bprint(f"2. Total : {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    solve_1("./input/test.csv")
    # solve_1("./input/day_12.csv")

    # solve_2("./input/test.csv")
    # solve_2("./input/day_12.csv")