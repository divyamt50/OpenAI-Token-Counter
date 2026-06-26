from fastapi import FastAPI
import tiktoken
import requests
from schema import TokenRequest

app = FastAPI()

def get_encoding(text:str):
    encoding = tiktoken.encoding_for_model("gpt-4.1-mini")
    tokens = encoding.encode(text)
    return tokens, encoding


@app.get("/")
async def home():
    return ({"health check":"passed"})

@app.post("/api/get_token_count")
async def get_token_count(request:TokenRequest):
    tokens, _ = get_encoding(request.input_string)
    return {"total token count":tokens}

@app.post("/api/get_individual_token_count")
async def get_individual_token_count(request:TokenRequest):
    tokens, encoding = get_encoding(request.input_string)

    res = []

    for token_id in tokens:
        word = encoding.decode([token_id])
        res.append({token_id:word})

    return res