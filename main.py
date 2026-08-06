from ConfigParser.LarkParser import LarkParser
from KnowledgeContainer.SQLiteContainer import SQLiteContainer


class Arma3ConfigViewer:

    def __init__(self, config_path: str, db_path: str):
        self.__config_path = config_path
        self.__db_path = db_path
        self.__parser = LarkParser()

        with SQLiteContainer(self.__db_path) as container:
            self.__parser(self.__config_path, container)

    def get_graph(self):
        return SQLiteContainer(self.__db_path)


if __name__ == "__main__":
    arma_mock_config_path = "data/test_config.cpp"
    arma_test_db_path = "test.db"

    app = Arma3ConfigViewer(arma_mock_config_path, arma_test_db_path)
    
    graph = app.get_graph()
    print(f"Nodes: {graph.number_of_nodes()}, Edges: {graph.number_of_edges()}")
    
    target_mag = "Entity_magazines_45Rnd_545x39_Mag_F"
    if graph.has_node(target_mag):
        users = [edge[0] for edge in graph.in_edges(target_mag)]
        print(f"{target_mag} used by: {users}")