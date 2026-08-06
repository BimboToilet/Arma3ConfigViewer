from abc import ABC, abstractmethod


class KnowledgeContainer(ABC):
    @abstractmethod
    def add_node(self, id: str, label: str, type: str):
        pass

    @abstractmethod
    def add_edge(self, parent_id: str, child_id: str, relation: str):
        pass

    @abstractmethod
    def has_node(self, id: str) -> bool:
        pass

    @abstractmethod
    def get_node_data(self, id: str):
        pass

    @abstractmethod
    def number_of_nodes(self):
        pass

    @abstractmethod
    def number_of_edges(self):
        pass

    @abstractmethod
    def in_edges(self, id: str, relation: str = None):
        pass

    @abstractmethod
    def out_edges(self, id: str, relation: str = None):
        pass

    @abstractmethod
    def get_class_property(self, class_id: str, property_name: str):
        pass

    @abstractmethod
    def __enter__(self):
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass