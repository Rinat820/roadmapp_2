import threading  
import time  

from actions.turn_actions.advance import Advance
from actions.turn_actions.respawn import Respawn

from render import Render


class Simulation():
    
    running = False
    
    def next_turn(self, grid):
        Advance.advance(grid = grid)
        Respawn.respawn_if_low(grid = grid)
        Render.rendering(grid = grid)
        print("\n")


    def start_simulation(self, grid):
        while self.running: 
            time.sleep(3)
            self.next_turn(grid = grid)
        print("Поток симуляции завершил работу.")


    def pause_simulation(self):
        if self.running:
            self.running = False
            print("Отправлен запрос на остановку симуляции...")
        else:
            print("Симуляция уже остановлена или не запущена.")


    def command_processing(self, grid):
        command = input("Введите команду: ")
        match command:
            case "next":
                if self.running:
                    print("Симуляция уже запущена.")
                    return None
                self.next_turn(grid = grid)

            case "start":
                if self.running:
                    print("Симуляция уже запущена.")
                    return None
                
                self.running = True
                
                simulation_thread = threading.Thread(target=self.start_simulation, args=(grid,))
                simulation_thread.start()
                
            case "pause":
                self.pause_simulation()

            case _:
                print("Некорректная команда")
