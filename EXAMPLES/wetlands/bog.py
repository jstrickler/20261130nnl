from wetlands.organicwetland import OrganicWetland

class Bog(OrganicWetland):
    def __init__(self, name) -> None:
        super().__init__(name)

    def _calculate_peat_density(self):
        pass

