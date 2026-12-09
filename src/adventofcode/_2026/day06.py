from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Light = namedtuple('Light', ['id', 'links'])

class Solution(BaseSolution):


    def part1(self, input: str) -> int:
        lights = self.build_lights(self.parse_input(input))
        grid = self.build_grid(lights)
        # self.print_grid(grid)

        # find the center point
        middle_row = grid[len(grid) // 2]
        middle_light = middle_row[len(middle_row) // 2]
        return middle_light.id


    def part2(self, input: str) -> int:
        return 0

    """ turn the input list into a dictionary. key: the node label. value: set of points it connects to."""
    def parse_input(self, input: str):
        points = {}
        for line in to_lines(input.strip()):
            parts = line.split("-")
            id = parts[0]
            links = parts[1].split(",")
            points.setdefault(id, set())
            for value in links:
                points.get(id).add(value)
                points.setdefault(value, set())
                points.get(value).add(id)
        return points
    

    """convert the data into Light tuples, to make the rest of the code more readable"""
    def build_lights(self, points) -> dict:
        lights = {}
        for key, value in points.items():
            light = Light(key, value)
            lights[light.id] = light
        return lights


    """Build the grid of lights."""
    def build_grid(self, lights: dict) -> list:
        grid = []
        row = self.build_first_row(lights)
        grid.append(row)
        while(len(lights) > 0):
            prev_row = row
            row = self.build_next_row(prev_row, lights)
            grid.append(row)
        return grid


    """ Builds a dict containing all the edge pieces (link to 3 others)"""
    def find_edges(self, lights: dict):
        edges = {}
        for id, light in lights.items():
            if len(light.links) < 4:
                # this is an edge piece, maybe a corner.
                edges[id] = light
        return edges


    """Finds any corner piece (link to 2 others)"""
    def find_corner(self, edges: dict):
        for light in edges.values():
            if len(light.links) == 2:
                break
        return light


    """Builds any row except the first one."""
    def build_next_row(self, upper_row: list, lights: dict) -> list:
        row = []
        for i in range(len(upper_row)):
            upper_light = upper_row[i]
            this_id = upper_light.links.pop() # remove the last value
            this_light = lights.pop(this_id)
            this_light.links.remove(upper_light.id)
            if i != 0:
                left_light = row[i-1]
                left_light.links.remove(this_id)
                this_light.links.remove(left_light.id)
            row.append(this_light)
        return row


    """Builds the first row of the grid, starting with an arbitrary corner piece."""
    def build_first_row(self, lights: dict) -> list:        
        # find a corner to start with
        row = []
        edges = self.find_edges(lights)
        corner = self.find_corner(edges)
        row.append(corner)
        edges.pop(corner.id)
        lights.pop(corner.id)

        # loop to build the rest of the row
        prev_light = corner
        this_light = None
        on_corner = False
        while not on_corner:
            for light in edges.values():
                if prev_light.id in light.links:
                    this_light = light # found it!
                    break 
            prev_light.links.remove(this_light.id)
            this_light.links.remove(prev_light.id)
            edges.pop(this_light.id)
            lights.pop(this_light.id)
            row.append(this_light)
            if len(this_light.links) == 1:
                # if only 1 link remaining, there's nothing to the right of it
                on_corner = True
            prev_light = this_light
            this_light = None
        return row


    def print_grid(self, grid: list):
        for row in grid:
            print("\t".join(light.id for light in row))
