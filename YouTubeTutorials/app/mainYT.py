from fastapi import FastAPI

app = FastAPI()

@app.get("/base/{a:str}")
def get_name(a: str) -> str:
    return f"Hello, {a}"

@app.get("/")
def hello():
    return ("Hello")


@app.get("/path/{message}")
def pathVariable(message: str):
    return {
        "message": message
    }
      

@app.get("/query")
def queryParam(q:str="", r:str=""):
    return {
        "query" : q,
        "query2": r
    }
