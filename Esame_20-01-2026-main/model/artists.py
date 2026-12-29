from dataclasses import dataclass

@dataclass
class Artists:
    id1 : int
    name1 : str
    id2 : int
    name2 : str
    totali : int

    def __eq__(self, other):
        return isinstance(other, Artists) and self.id1 == other.id1 and self.id2 == other.id2

    def __hash__(self):
        return hash((self.id1, self.id2))

    def __str__(self):
        return f"{self.name1} (ID: {self.id1})"

    def __repr__(self):
        return self.__str__()