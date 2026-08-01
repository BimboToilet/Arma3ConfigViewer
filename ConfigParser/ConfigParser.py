from abc import ABC, abstractmethod
from pathlib import Path


from KnowledgeContainer.KnowledgeContainer import KnowledgeContainer


class ConfigParser(ABC):
    @abstractmethod
    def __call__(self, config_path: Path, graph: KnowledgeContainer):
        pass