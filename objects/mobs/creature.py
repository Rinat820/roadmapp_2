from abc import ABC, abstractmethod
import random
from typing import Type


from objects.entity import Entity
from map import Map


class Creature(Entity, ABC):
    def __init__(self, health: int):
        self.health = health


    target: Type[Entity] | None = None


    @abstractmethod
    def take_action(self, goal, grid):
        pass


    def get_neighboring_cells_in_radius(self, position, radius=1):
        """Получаем список координат соседних клеток"""
        x, y = position
        neighbors = []
        
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if dx == 0 and dy == 0:  
                    continue
                nx, ny = x + dx, y + dy
                neighbors.append((nx, ny))       
        return neighbors


    def checking_neighbors(self, position, target, grid):
        """Получаем список целей в радиусе и фильтруем координаты за пределами поля"""
        neighbors = self.get_neighboring_cells_in_radius(position=position)
        result = []

        for i in neighbors:
            if target is None:
                if i in grid and grid[(i)] is None:
                    result.append(i)
            else:
                if i in grid and isinstance(grid[(i)], target):
                    result.append(i)

        if not result:
            return None
        return result


    def move(self, start, goal, grid):
        if goal in grid and grid[goal] is None:
            grid[goal] = grid[start]
            grid[start] = None
            return True
        return False


    def delete_object(self, goal, grid):
        if goal in grid:
            grid[goal] = None
            return True
        return False


    def bfs_path(self, grid, start, goal):
        if not grid:
            return None
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Вверх, вниз, влево, вправо
        queue = [start]  
        visited = set([start])
        parent = {start: None}  # Для реконструкции пути
        
        while queue:
            current = queue.pop(0)  
            if isinstance(grid[(current)], goal):
                path = []
                while current is not None:
                    path.append(current)
                    current = parent[current]
                path.reverse()  
                return path[1:]
            
            for dr, dc in directions:
                nr, nc = current[0] + dr, current[1] + dc
                if 1 <= nr <= 10 and 1 <= nc <= 10 and (nr, nc) not in visited:
                    if grid[(nr, nc)] is None or isinstance(grid[(nr, nc)], goal):
                        visited.add((nr, nc))
                        queue.append((nr, nc))  
                        parent[(nr, nc)] = current
        
        return None  


    def make_move(self, position, grid):
        targets = self.checking_neighbors(position = position, target = self.target, grid = grid)
        if targets:
            new_target = random.choice(targets)
            self.take_action(goal = new_target, grid = grid)
            return True


        path = self.bfs_path(grid = grid, start = position, goal = self.target)
        if path:
            path = path[0]
            self.move(start = position, goal = path, grid = grid)
            return True
        

        free_cells = self.checking_neighbors(position = position, target = None, grid = grid)
        if free_cells:
            free_cell = random.choice(free_cells)
            self.move(start = position, goal = free_cell, grid = grid)
            return True
        

        return None




        
            



