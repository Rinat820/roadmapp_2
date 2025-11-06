from objects.mobs.predator import Predator


class PredatorGenerator():
    @staticmethod
    def create_predator(coords, grid):
        obj = Predator(100, 50)
        grid[(coords)] = obj
        return True