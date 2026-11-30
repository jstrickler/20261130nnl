from wetlands.mineralwetland import MineralWetland

class Swamp(MineralWetland):
    def __init__(self, name, source) -> None:
        super().__init__(name, source)

    @property
    def average_depth(self):
        return self._average_depth
    
    @average_depth.setter
    def average_depth(self, value):
        self._average_depth = value
    
    @property
    def minimum_depth(self):
        return self._minimum_depth
    
    @minimum_depth.setter
    def minimum_depth(self, value):
        self._minimum_depth = value
    
    @property
    def maximum_depth(self):
        return self._maximum_depth
    
    @maximum_depth.setter
    def maximum_depth(self, value):
        self._maximum_depth = value
    