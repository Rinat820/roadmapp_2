from map import Map
from simulation import Simulation

from actions.init_actions.populate_map import PopulateMap

from render import Render


class StartSimulation():
    @staticmethod
    def start_simulation(grid):
        print("""Добро пожаловать в симуляцию
              Список команд:
              next - отрендерить ход
              start - запустить цикл рендера ходов
              pause - остановить цикл рендера\n\n\n""")
        
        PopulateMap.populate_map(grid = grid)
        Render.rendering(grid = grid)
        simulation = Simulation()
        
        while True:
            simulation.command_processing(grid = grid)
        

if __name__ == "__main__":
    game_map = Map.my_dict
    StartSimulation.start_simulation(grid = game_map)
    