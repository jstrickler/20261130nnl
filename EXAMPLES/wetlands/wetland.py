class Wetland:
    def __init__(self, name) -> None:
        self._name = name
        self._ph = None

    @property
    def name(self):
        return self._name
    
    @property
    def ph(self):
        return self._ph
    
    @ph.setter
    def ph(self, value):
        self._ph = value
    
    @classmethod
    def get_number_of_wetlands(cls):
        pass