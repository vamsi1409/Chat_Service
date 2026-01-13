from abc import ABC, abstractmethod

class BaseLLM(ABC):
    def __init__(self,item):
        self.timeout=item.get("timeout")
        self.max_tokens=item.get("max_tokens")
        self.temperature=item.get("temperature")
        self.message_id=item.get("messageId")
    
    @abstractmethod
    def generate(self):
        pass