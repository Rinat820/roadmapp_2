class ObjectCounter():
    @staticmethod
    def count_objects(type_obj, grid):
        result = []
        for key in list(grid.keys()):
            if type_obj == None:
                if grid[(key)] is None:
                    result.append(key)
            else:
                if isinstance(grid[(key)], type_obj):
                    result.append(key)
        return result
    