import random

from actions.generations.herbivore_generator import HerbivoreGenerator
from actions.generations.predator_generator import PredatorGenerator
from actions.generations.object_generator import ObjectGenerator

from objects.static_objects import Grass, Rock, Tree
from actions.object_counting import ObjectCounter


class PopulateMap():
    @staticmethod
    def populate_map(grid):
        free_cells = ObjectCounter.count_objects(grid = grid, type_obj = None)
        names = [Grass, Rock, Tree]
        cells = random.sample(free_cells, k=10)

        for i in range(2):
            HerbivoreGenerator.create_herbivore(coords = cells[0], grid = grid)
            cells.remove(cells[0])
            PredatorGenerator.create_predator(coords = cells[0], grid = grid)
            cells.remove(cells[0])

            for x in names:
                ObjectGenerator.create_obj(type_obj = x, coords = cells[0], grid = grid)
                cells.remove(cells[0])
