from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def default():
    return "Hello from fast api"

@app.get("/name")
def sayname():
    return "Hello from fast api - /name"