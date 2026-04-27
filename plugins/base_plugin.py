from abc import ABC, abstractmethod

class BasePlugin(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        """Name of the plugin"""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Description of what the plugin does"""
        pass

    @abstractmethod
    def run(self, target: str, **kwargs) -> dict:
        """
        Executes the plugin logic.
        :param target: IP address or hostname to investigate.
        :param kwargs: Additional arguments (e.g., port scan types).
        :return: Dictionary containing the results.
        """
        pass
