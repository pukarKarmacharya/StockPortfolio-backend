from abc import ABC, abstractmethod


class ArchRepo(ABC):
    @abstractmethod
    def get_name(self) -> str:
        """Returns the name of the architecture."""
