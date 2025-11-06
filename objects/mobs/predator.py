from objects.mobs.creature import Creature
from objects.mobs.herbivore import Herbivore


class Predator(Creature):
    def __init__(self, health: int, damage: int):
        super().__init__(health)
        self.damage = damage
    

    visual = "🟥"


    target = Herbivore


    def take_action(self, goal, grid):
        g = grid[goal]
        g.health -= self.damage
        if g.health <= 0:
            self.delete_object(goal = goal, grid = grid)