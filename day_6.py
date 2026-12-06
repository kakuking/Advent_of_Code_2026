# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from typing import Tuple
from math import sqrt, floor
from utils import read_file, set_print, print, bprint, Point


class LightGrid:
    def __init__(self, data: list[str]):
        self.connections = self.find_connections(data)
        self.grid = self.create_grid()
        
        # print(f"{self.grid}")
        
    def create_grid(self) -> list[list[int]]:
        num_lights = len(self.connections)
        square_side: int = floor(sqrt(num_lights))
    
        grid: list[list[int]] = [[0 for _ in range(square_side)] for _ in range(square_side)]
        
        connections: dict[int, list[int]] = {
            key: neighbours.copy()
            for key, neighbours in self.connections.items()
        }
        
        current_borders = self.find_borders(connections)
        cur_layer = 0
        
        while True:
            self.set_border(cur_layer, current_borders, grid)

            cur_layer += 1
            
            all_borders: list[int] = []
        
            for border in current_borders:
                all_borders.extend(border)

            for border_light in all_borders:
                connections.pop(border_light, [])
                for key, connected_lights in connections.items():
                    if border_light in connected_lights:
                        connections[key].remove(border_light)
                        
            if len(connections.keys()) == 0:
                break
                
            current_borders = self.find_borders(connections,tl=current_borders[0][1],tlr=current_borders[0][2])
        
        return grid
    
    def set_border(self, layer: int, borders: list[list[int]], grid: list[list[int]], offset: int=0):
        side_length = len(grid)

        cur_point = Point(layer, layer)
        cur_border = (offset) % 4
        for light in borders[cur_border]:
            grid[cur_point.y][cur_point.x] = light
            cur_point = cur_point.right()

        if len(borders) == 1:
            return
        
        cur_point = Point(side_length-1-layer, layer)
        cur_border = (offset+1)%4
        for light in borders[cur_border]:
            grid[cur_point.y][cur_point.x] = light
            cur_point = cur_point.up()
            
        cur_point = Point(side_length-1-layer, side_length-1-layer)
        cur_border = (offset+2)%4
        for light in borders[cur_border]:
            grid[cur_point.y][cur_point.x] = light
            cur_point = cur_point.left()
        
        cur_point = Point(layer, side_length-1-layer)
        cur_border = (offset+3)%4
        for light in borders[cur_border]:
            grid[cur_point.y][cur_point.x] = light
            cur_point = cur_point.down()

    def find_borders(self, connections: dict[int, list[int]], tl:int = -1, tlr:int = -1) -> list[list[int]]:
        connection_keys = list(connections.keys())
        if len(connection_keys) == 1:
            return [[connection_keys[0]]]
        if len(connection_keys) == 0:
            return [[]]

        borders: list[list[int]] = [[], [], [], []] # t, r, b, l

        visited: set[int] = set()

        for light, connected_lights in connections.items():
            if len(connected_lights) == 2: # is a corner
                if tl != -1 and tl not in self.connections[light]:
                    continue
                    
                borders[0].append(light)
                visited.add(light)
                for connected_light in connected_lights:
                    if len(connections[connected_light]) == 3:
                        if tlr != -1 and tlr not in self.connections[connected_light]:
                            continue
                        borders[0].append(connected_light)
                        visited.add(connected_light)
                        break
                break

        queue: list[int] = [borders[0][1]]
        cur_border: int = 0

        while len(queue) > 0:
            light = queue.pop()
            for connected_light in connections[light]:
                if len(connections[connected_light]) < 4 and connected_light not in visited:
                    queue.append(connected_light)
                    borders[cur_border].append(connected_light)
                    visited.add(connected_light)

                    if len(connections[connected_light]) == 2:
                        cur_border += 1
                        borders[cur_border].append(connected_light)
                    break
        
        borders[-1].append(borders[0][0])
        return borders

    def find_center(self) -> int:
        side_length = len(self.grid)
        center_idx = int(side_length / 2)
        
        return self.grid[center_idx][center_idx]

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
    
    def find_coord(self, light: int, mods: Tuple[Point, int, int]=(Point(0,0),0,0)) -> Point:
        for y, row in enumerate(self.grid):
            for x, cur_light in enumerate(row):
                if cur_light == light:
                    return self.apply_mods(Point(x, y), mods)
        
        return Point(-1, -1)
    
    def apply_mods(self, point: Point, mods: Tuple[Point, int, int]=(Point(0,0),0,0)) -> Point:
        ret_point = point
        if mods[2] == 1:
            ret_point = Point(point.y, point.x)
        elif mods[2] == 2:
            ret_point = Point(-point.y, -point.x)

        rot = mods[1]
        
        # 0 deg rotation a,b -> a, b
        if rot == 0:
            ret_point = ret_point
        
        # 90 deg rotation a,b -> b, -a
        if rot == 1:
            ret_point = Point(ret_point.y,-ret_point.x)
        
        # 180 deg rotation a,b -> -a, -b
        if rot == 2:
            ret_point = Point(-ret_point.x,-ret_point.y)
        
        # 270 deg rotation a,b -> -b, a
        if rot == 3:
            ret_point = Point(-ret_point.y,ret_point.x)
    
        ret_point = ret_point + mods[0]
        
        return ret_point

    def at(self, point: Point) -> int:
        return self.grid[point.y][point.x]

    # returns a tuple of a delta, then a clockwise rotation, then a int to show it flips along x=y(1), y=-x(2) or not (0)
    def modify_to_pin(self, pins: list[Tuple[int, Point]]) -> Tuple[Point, int, int]:

        pins_cur: list[Point] = [self.find_coord(pin[0]) for pin in pins]
        
        target_01 = pins[0][1] - pins[1][1]
        target_21 = pins[2][1] - pins[1][1]
        target_orientation = target_01.x*target_21.y - target_01.y*target_21.x
        
        actual_01 = pins_cur[0] - pins_cur[1]
        actual_21 = pins_cur[2] - pins_cur[1]
        actual_orientation = actual_01.x*actual_21.y - actual_01.y*actual_21.x
        
        flip: int = 0
        if actual_orientation*target_orientation < 0:
            flip: int = 2 if actual_orientation < 0 else 1 

        rot = 0
        for cur_rot in [0,1,2,3]:
            cur_mods = (Point(0,0),cur_rot,flip)
            flipped_01 = self.apply_mods(pins_cur[0],cur_mods) - self.apply_mods(pins_cur[1],cur_mods)
            flipped_21 = self.apply_mods(pins_cur[2],cur_mods) - self.apply_mods(pins_cur[1],cur_mods)

            if flipped_01 == target_01 and flipped_21 == target_21:
                rot = cur_rot
                break
        
        cur_mods = (Point(0,0),rot,flip)

        target_0_coord = pins[0][1]
        flipped_rotated_0_coord = self.find_coord(pins[0][0], cur_mods)
        
        delta = Point(0,0)
        if target_0_coord != flipped_rotated_0_coord:
            delta = target_0_coord - flipped_rotated_0_coord

        return (delta, rot, flip)

def solve_1(filename: str) -> int:
    data = read_file(filename, "\n")
    
    light_grid = LightGrid(data)
    
    center = light_grid.find_center()

    bprint(f"1. Center of grid : {center}")
    return center

def solve_2(filename: str, target: int, pins: list[Tuple[int, Point]]) -> Point:
    data = read_file(filename, "\n")
    
    light_grid = LightGrid(data)
    
    mods = light_grid.modify_to_pin(pins)
    
    coords_of_target = light_grid.find_coord(target, mods)
    
    bprint(f"2. Coordinate of light {target} -> {coords_of_target}")
    return coords_of_target

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_6.csv")

    test_pins: list[Tuple[int, Point]] =    [(1,Point(11,20)), (2,Point(10,22)), (3,Point(12,20))]
    test_target = 7
    pins: list[Tuple[int, Point]] =         [(1,Point(47,30)), (2,Point(29,59)), (3,Point(56,35))]
    target = 2026
    # solve_2("./input/test.csv", test_target, test_pins)
    solve_2("./input/day_6.csv", target, pins)