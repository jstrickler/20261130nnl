from wetlands.wetland import Wetland

class OrganicWetland(Wetland):
    def __init__(self, name, peat_depth) -> None:
        super().__init__(name)
        self._peat_depth = peat_depth
    
    @property
    def peat_depth(self):
        return self._peat_depth
    
    @peat_depth.setter
    def peat_depth(self, value):
        self._peat_depth = value
    
    @staticmethod
    def calculate_peatiness():
        pass


