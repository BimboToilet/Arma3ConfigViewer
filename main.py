from ConfigParser.LarkParser import LarkParser
from KnowledgeContainer.NetworkXContainer import NetworkXContainer


class Arma3ConfigViewer:

    def __init__(self, config_path: str):
        self.__config_path = config_path
        self.__parser = LarkParser()
        self.__knowledge_container = NetworkXContainer()
        self.__parser(self.__config_path, self.__knowledge_container)

    def get_graph(self):
        return self.__knowledge_container


if __name__ == "__main__":
    arma_mock_config_path = "data/test_config.cpp"

    app = Arma3ConfigViewer(arma_mock_config_path)
    
    graph = app.get_graph()
    print(f"Nodes: {graph.number_of_nodes()}, Edges: {graph.number_of_edges()}")
    
    target_mag = "Entity_magazines_45Rnd_545x39_Mag_F"
    if graph.has_node(target_mag):
        users = [edge[0] for edge in graph.in_edges(target_mag)]
        print(f"{target_mag} used by: {users}")