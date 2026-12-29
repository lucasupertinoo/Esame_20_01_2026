from dataclasses import dataclass

@dataclass
class Artist:
    id : int
    name : str

    def __eq__(self, other):
        return isinstance(other, Artist) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"{self.name} (ID: {self.id})"

    def __repr__(self):
        return self.__str__()