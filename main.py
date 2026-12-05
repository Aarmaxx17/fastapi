'''
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message":"hello world"}'''

'''
from fastapi import FastAPI

app = FastAPI()

@app.post("/")
def create_root(data: dict):
    return {"received": data}'''

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "hello world"}



