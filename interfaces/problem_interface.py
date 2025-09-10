from abc import ABC, abstractmethod

class ProblemInterface(ABC):
    @abstractmethod
    def solve(self, *args, **kwargs):
        pass

    # @abstractmethod
    # def verify(self, input: str, output: str) -> bool:
    #     pass