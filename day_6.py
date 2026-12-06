# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from math import sqrt, floor
from utils import read_file, set_print, print, bprint


class LightGrid:
    def __init__(self, data: list[str]):
        self.connections = self.find_connections(data)

    def find_remaining_borders(self) -> list[list[int]]:
        connection_keys = list(self.connections.keys())

        if len(connection_keys) == 1:
            return [[connection_keys[0]]]

        borders: list[list[int]] = [[], [], [], []] # t, r, b, l

        visited: set[int] = set()

        for light, connected_lights in self.connections.items():
            if len(connected_lights) == 2:
                borders[0].append(light)
                visited.add(light)
                for connected_light in connected_lights:
                    if len(self.connections[connected_light]) == 3:
                        borders[0].append(connected_light)
                        visited.add(connected_light)
                        break
                break

        queue: list[int] = [borders[0][0]]
        cur_border: int = 0


        while len(queue) > 0:
            light = queue.pop()
            for connected_light in self.connections[light]:
                if len(self.connections[connected_light]) < 4 and connected_light not in visited:
                    queue.append(connected_light)
                    borders[cur_border].append(connected_light)
                    visited.add(connected_light)

                    if len(self.connections[connected_light]) == 2:
                        cur_border += 1
                        borders[cur_border].append(connected_light)
                    break
        
        return borders

    def find_remaining_border_lights(self) -> list[int]:
        borders = self.find_remaining_borders()
        all_border: list[int] = []
        
        for border in borders:
            all_border.extend(border)
        
        return all_border

    def find_center(self) -> int:
        num_lights = len(self.connections)
        square_side: int = floor(sqrt(num_lights))
    
        grid: list[list[int]] = [[0 for _ in range(square_side)] for _ in range(square_side)]
        
        border_lights = self.find_remaining_border_lights()
        
        while len(border_lights) > 1:
            for border_light in border_lights:
                self.connections.pop(border_light, [])
                for key, connected_lights in self.connections.items():
                    if border_light in connected_lights:
                        connected_lights.remove(border_light)
            
            border_lights = self.find_remaining_border_lights()
        
        return border_lights[0]

    def find_connections(self, data: list[str]) -> dict[int, list[int]]:
        connections: dict[int, list[int]] = {}
        
        for datum in data:
            lr = datum.split("-")
            l = int(lr[0])
            rs: list[int] = [int(x) for x in lr[1].split(",")]

            l_conn: list[int] = connections.get(l, [])
            l_conn.extend(rs)
            connections[l] = l_conn
            
            for r in rs:
                r_conn: list[int] = connections.get(r, [])
                r_conn.append(l)
                connections[r] = r_conn
        
        return connections

def solve_1(filename: str) -> int:
    data = read_file(filename, "\n")
    
    light_grid = LightGrid(data)
    
    center = light_grid.find_center()

    bprint(f"1. Center of grid : {center}")
    return center

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    bprint(f"2. Total : {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_6.csv")

    # solve_2("./input/test.csv")
    # solve_2("./input/day_6.csv")