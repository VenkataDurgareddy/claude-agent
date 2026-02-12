from abc import ABC, abstractmethod
from typing import Any, Dict


class Tool(ABC):
    name: str
    description: str

    @abstractmethod
    def schema(self) -> Dict[str, Any]:
        """Claude tool schema"""
        pass

    @abstractmethod
    async def run(self, **kwargs) -> str:
        """Execute tool"""
        pass
