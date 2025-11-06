class ObjectGenerator():
    @staticmethod
    def create_obj(type_obj, coords, grid):
        """Создает обект переданного класса(для статических простых объектов)"""
        obj = type_obj()
        grid[(coords)] = obj
        return True


