import streamlit as st
from fastapi import FastAPI
from main import Chatt
import requests
import json
import os

st.title("Chat Completion")
system_promt = st.text_input("Enter your system prompt")
text = st.text_input("Enter your text")
left, center, right = st.columns([3, 4, 3])

with center:
    model = st.selectbox(
        "Choose a model",
        ["meta-llama/llama-3.3-70b-instruct:free", "gemini-3-flash-preview","allenai/molmo-2-8b:free","nvidia/nemotron-3-nano-30b-a3b:free"]
    )
with left:
    temperature = st.slider("Temp", 0.0, 1.0, 0.7)
with right:
    max_tokens = st.number_input(
    "Enter Max Output Tokens value",
    min_value=0,
    step=10
    )

item={
  "messages": [
      {"role":"system","content":system_promt},
    {"role":"user","content":text}
  ],
  "model": model,
  "max_tokens": max_tokens,
  "temperature": temperature,
  "timeout": 0,
  "messageId": "98765467890"
}
url=os.getenv("chat_url")
chat_api=os.getenv("x_api_key")
headers={"Content-Type": "application/json","x-api-key":chat_api}
data=Chatt(**item)
print("type********",type(data))

if st.button("generate"):
    response=requests.post(url+"/chat",json=data.model_dump(mode="json"),headers=headers)
    print("#######################",response)
    output=json.loads(response.content)
    st.write(output.get("response"))



