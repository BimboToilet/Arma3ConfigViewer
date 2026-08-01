import networkx as nx


from KnowledgeContainer.KnowledgeContainer import KnowledgeContainer


class NetworkXContainer(KnowledgeContainer):
    def __init__(self):
        self.__graph = nx.DiGraph()

    def add_node(self, id, label, type):
        return self.__graph.add_node(id, label=label, type=type)

    def has_node(self, id):
        return self.__graph.has_node(id)

    def add_edge(self, parent_id, child_id, relation):
        return self.__graph.add_edge(parent_id, child_id, relation=relation)

    def number_of_edges(self):
        return self.__graph.number_of_edges()

    def number_of_nodes(self):
        return self.__graph.number_of_nodes()

    def in_edges(self, id):
        return self.__graph.in_edges(id)

    def out_edges(self, id):
        return self.__graph.out_edges(id)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
