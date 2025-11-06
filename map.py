class Map():
    empty_map = [(x, y) for x in range(1, 11) for y in range(1, 11)]
    my_dict = {coord: None for coord in empty_map}



class TestMap():
    @classmethod
    def sas(cls):
        Map.my_dict[(1, 1)] = 'hi'

#TestMap.sas()
#print(Map.my_dict[(-1,1)])