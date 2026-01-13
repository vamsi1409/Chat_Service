from openai import OpenAI
from google import genai
from google.genai import types
from base import BaseLLM
from loguru import logger
import os

class OpenaiClient(BaseLLM):
    def __init__(self, item):
        self.model=item.get("model")
        self.messages=item.get("messages")
        self.show_models=item.get("show_models")
        self.response=item.get("response")
        self.client=None
        super().__init__(item)

    def client_creation(self):
        self.client=OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"),base_url="https://openrouter.ai/api/v1")
            

    def generate(self):
        if not self.client:
            self.client_creation()

        if self.response:
            res=self.client.responses.create(model=self.model,input=self.messages,temperature=self.temperature,max_output_tokens=self.max_tokens)
            print("client****************",res)
        return {
            "response":res.output[0].content[0].text,
            }


class GenaiClient(BaseLLM):
    def __init__(self, item):
        self.model=item.get("model")
        self.messages=item.get("messages")
        self.show_models=item.get("show_models")
        self.response=item.get("response")
        self.client=None
        super().__init__(item)

    def client_creation(self):
        self.client=genai.Client(api_key=os.getenv("GOOGLE_API_KEY"),base_url="https://openrouter.ai/api/v1")

    def generate(self):
        if not self.client:
            self.client_creation()

        if self.show_models:
            models = self.client.models.list()
        for k in self.messages:
            if k.get("role")== "system":
                system= k.get("content")
            else:
                content=k.get("content")
        if self.response:
            res = self.client.models.generate_content(model=self.model,contents=content,
                config=types.GenerateContentConfig(
                    system_instruction=system,
                    max_output_tokens=self.max_tokens,
                    temperature=self.temperature,
                )
            )
            print("############################",res.text)

        return {
            "response": res.text
            }
