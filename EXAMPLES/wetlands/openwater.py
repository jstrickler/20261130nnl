from wetlands.mineralwetland import MineralWetland

class OpenWater(MineralWetland):
    def __init__(self, name, source) -> None:
        super().__init__(name, source)

    def get_satellite_view(self):
        pass

