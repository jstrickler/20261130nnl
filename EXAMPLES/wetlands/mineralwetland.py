from wetlands.wetland import Wetland

class MineralWetland(Wetland):
    def __init__(self, name, source) -> None:
        super().__init__(name)
        self._source = source

    @property
    def source(self):
        return self._source
    
    @source.setter
    def source(self, value):
        self._source = value
    