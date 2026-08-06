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

    def get_node_data(self, id):
        if self.__graph.has_node(id):
            return self.__graph.nodes[id]
        return None

    def number_of_edges(self):
        return self.__graph.number_of_edges()

    def number_of_nodes(self):
        return self.__graph.number_of_nodes()

    def in_edges(self, id, relation = None):
        edges = self.__graph.in_edges(id, data=True)
        if relation:
            return [(u, v) for u, v, data in edges if data.get('relation') == relation]
        return [(u, v) for u, v, data in edges]

    def out_edges(self, id, relation = None):
        edges = self.__graph.out_edges(id, data=True)
        if relation:
            return [(u, v) for u, v, data in edges if data.get('relation') == relation]
        return [(u, v) for u, v, data in edges]

    def get_class_property(self, class_id, property_name):
        out_edges = self.out_edges(class_id, relation="contains")
        prefix = f"{property_name}="
        
        for _, child_id in out_edges:
            node_data = self.get_node_data(child_id)
            if node_data and node_data.get('type') == 'property':
                label = node_data.get('label', '')
                if label.startswith(prefix):
                    return label[len(prefix):]
        return None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
