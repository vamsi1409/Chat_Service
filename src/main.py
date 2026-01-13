from typing import List, Dict
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
from openai import OpenAI
from Model import OpenaiClient
from Model import GenaiClient
from loguru import logger
import os
import uvicorn

APIHEADER=APIKeyHeader(name="X-API-KEY")

def Authenticate(x_api_key=Depends(APIHEADER)):
    if x_api_key==os.getenv("x_api_key"):
        return True
    raise HTTPException(status_code=401, detail="Invalid Api Key")
app=FastAPI(dependencies=[Depends(Authenticate)])

class Chatt(BaseModel):
    messages: List[Dict]
    model: str
    max_tokens: int
    temperature: float
    timeout: int
    messageId: str
    show_models: bool = Field(default=False)
    response: bool = Field(default=True)

@app.get("/")
def hello():
    return "hello world"

@app.post("/chat")
def Chat(item: Chatt):
    item=item.model_dump(mode="json")
    print("**********",type(item))
    if "gemini" in item["model"]:
        llm=GenaiClient(item)
    else:
        llm=OpenaiClient(item)
    response=llm.generate()
    return response

if __name__=="__main__":
    uvicorn.run("main:app",port=7500,reload=True)
