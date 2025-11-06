from objects.mobs.creature import Creature
from objects.static_objects import Grass


class Herbivore(Creature):
    def __init__(self, health: int):
        super().__init__(health)


    visual = "🟦"


    target = Grass


    def take_action(self, goal, grid):
        self.delete_object(goal = goal, grid = grid)