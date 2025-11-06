from objects.mobs.herbivore import Herbivore


class HerbivoreGenerator():
    @staticmethod
    def create_herbivore(coords, grid):
        obj = Herbivore(100)
        grid[(coords)] = obj
        return True