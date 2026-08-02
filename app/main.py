from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to TaskFlow API",
        "version": "1.0.0",
        "status": "online"
    } 

@app.get("/hello/{name}")
def greet_person(name: str):
    return{"greeting": f"Hello {name}!"}

@app.get("/hello/{fname}/{lname}")
def greet_person(fname: str, lname: str):
    return{"greeting": f"Hello {fname} {lname}!"}