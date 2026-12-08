import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        self._stazioni = DAO.get_all_stazioni()
        tratte = DAO.get_tratte_fino_anno(year)

        for id1, id2 in tratte:
            s1 = self._stazioni.get(id1)
            s2 = self._stazioni.get(id2)
            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        def get_num_connected_components(self):

            return nx.number_connected_components(self.G)

    def get_reachable_iterative(self, start):

        if start not in self.G:
            return []

        visitati = {start}
        da_visitare = deque([start])
        raggiungibili = []

        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
                    raggiungibili.append(vicino)

        return raggiungibili


    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)

        if set(a) != set(b):
            print("Attenzione!!!!!!: differenza tra BFS tree e visita iterativa:", set(a) ^ set(b))

        return a
