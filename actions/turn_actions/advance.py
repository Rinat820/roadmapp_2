from objects.mobs.creature import Creature


class Advance():
    @staticmethod
    def advance(grid):
        mobs = []
        for key in list(grid.keys()):  
            value = grid[(key)]  
            if value and isinstance(value, Creature):
                mobs.append(key)
        for m in mobs:
            mob = grid[(m)]
            if grid[(m)] and isinstance(mob, Creature):
                mob.make_move(position = m, grid = grid)       
        return True     