from objects.entity import Entity


class Render():
    @staticmethod
    def rendering(grid):
        for r in range(1,11):
            for c in range(1,11):
                obj = grid.get((r, c), None)
                if obj is None:
                    print('⬜', end=' ')  # Пустая клетка
                elif isinstance(obj, Entity):
                    print(f'{obj.visual}', end=' ')  
                else:
                    print('?', end=' ')  # Неизвестный объект
            print()  # Новая строка