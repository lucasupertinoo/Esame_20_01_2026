import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self.graph = nx.Graph()
        self._artists = {}

    def get_artista(self, n_album):
        self._artists = {}
        artisti = DAO.get_artista(n_album)
        if artisti is None:
            return None
        for elemento in artisti:
            self._artists[elemento.id] = elemento
        return self._artists

    def load_coppie(self, n_album):
        coppie = DAO.get_coppie(n_album)
        return coppie

    def build_graph(self, n_album):
        self.graph.clear()
        artisti = self.get_artista(n_album)
        coppie = self.load_coppie(n_album)

        if artisti is None:
            return
        if coppie is None:
            return

        for artista in artisti.values():
            if artista not in self.graph.nodes():
                self.graph.add_node(artista)

        for coppia in coppie:
            peso = coppia.totali
            self.graph.add_edge(self._artists[coppia.id1], self._artists[coppia.id2], weight=peso)

        return True

    def collegati(self, nome):
        self.couples = {}
        for vicino in self.graph.neighbors(nome):
            self.couples[vicino] = self.graph[nome][vicino]["weight"]
        return self.couples

    def artisticondurata(self, durata):
        artisticondurata = DAO.get_durata(durata)
        if artisticondurata is None:
            return
        return [self._artists[i] for i in set(artisticondurata) if i in self._artists]

    def cerca_cammino_massimo(self, N, partenza, artisticondurata):

        if partenza not in artisticondurata:
            return [], 0

        self.best_path = []
        self.best_peso = float("-inf")

        def ricorsione(parziale, peso_corrente):

            if len(parziale) == N:
                if peso_corrente > self.best_peso:
                    self.best_peso = peso_corrente
                    self.best_path = parziale.copy()
                return

            ultimo = parziale[-1]  # Fondamentale sempre

            for vicino in self.graph.neighbors(ultimo):
                if vicino not in artisticondurata or vicino in parziale:
                    continue
                parziale.append(vicino)
                ricorsione(parziale, peso_corrente + self.graph[ultimo][vicino]["weight"])
                parziale.pop()

        ricorsione([partenza], 0)
        return self.best_path, self.best_peso


