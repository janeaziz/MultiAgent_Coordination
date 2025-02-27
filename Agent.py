from abc import ABC, abstractmethod

class Agent(ABC):
    def __init__(self, id, contraintes, preferences):
        self.id = id
        self.contraintes = contraintes
        self.preferences = preferences

    @abstractmethod
    def agir(self):
        pass
