import random

from objects.mobs.herbivore import Herbivore
from objects.static_objects import Grass

from actions.generations.herbivore_generator import HerbivoreGenerator
from actions.generations.object_generator import ObjectGenerator

from actions.object_counting import ObjectCounter


class Respawn():
    @staticmethod
    def respawn_if_low(grid):
        free_cells = ObjectCounter.count_objects(grid = grid, type_obj = None)
        cells = random.sample(free_cells, k=4)
        
        h_count = len(ObjectCounter.count_objects(type_obj = Herbivore, grid = grid))
        if h_count < 2:
            x = 2 - h_count
            for i in range(x):
                HerbivoreGenerator.create_herbivore(grid = grid, coords = cells[0])
                cells.remove(cells[0])
                
        g_count = len(ObjectCounter.count_objects(type_obj = Grass, grid = grid))
        if g_count < 2:
            x = 2 - g_count
            for i in range(x):
                ObjectGenerator.create_obj(grid = grid, coords = cells[0], type_obj = Grass)
                cells.remove(cells[0])
                
        return True