# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from utils import read_file, set_print, print, bprint, Point

class Grid:
    def __init__(self, data: list[str]):
        self.grid: list[list[str]] = [list(datum.strip()) for datum in data]
        self.width = len(self.grid[0])
        self.height = len(self.grid)

        
    def at(self, idx: Point) -> int:
        if idx.x < 0 or idx.y < 0 or idx.x >= self.width or idx.y >= self.height:
            print("Out of bounds access")
            return -1
        
        return 1 if self.grid[idx.y][idx.x] == "#" else 0

def solve_1(filename: str) -> int:
    total: int = 0
    data: list[str] = read_file(filename, "\n")
    
    grid: Grid = Grid(data)
    
    largest_sq_side: int = min(grid.width, grid.height)

    for side in range(1, largest_sq_side+1):
        for x in range(0, grid.width-side):
            for y in range(0, grid.height-side):
                tl = Point(x, y)
                tr = tl + Point(side, 0)
                br = tl + Point(side, side)
                bl = tl + Point(0, side)
                
                if grid.at(tl) != 1 or grid.at(tr) != 1 or grid.at(bl) != 1 or grid.at(br) != 1:
                    continue
                
                total += 1
    
    bprint(f"1. Total non-tilted squares: {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    data: list[str] = read_file(filename, "\n")
    grid: Grid = Grid(data)

    for x in range(0, grid.width):
        for y in range(0, grid.height):
            tl = Point(x,y)
            if grid.at(tl) != 1:
                continue
            
            for a in range(x+1, grid.width):
                for b in range(y, grid.height):
                    tr = Point(a, b)
                    
                    if grid.at(tr) != 1:
                        continue
                            
                    delta = tr - tl
                    bl = tl + Point(-delta.y, delta.x)
                    br = bl + delta
                    
                    if grid.at(tl) != 1 or grid.at(tr) != 1 or grid.at(bl) != 1 or grid.at(br) != 1:
                        continue
                
                    total += 1
    
    bprint(f"2. Total squares including tilted: {total}")
    return total

if __name__ == "__main__":
    set_print(False)
    # solve_1("./input/test.csv")
    solve_1("./input/day_3.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_3.csv")