from fastapi import FastAPI

app = FastAPI()

@app.get("/widgets")
def list_widgets():
    return {"widgets": []}

@app.post("/widgets")
def create_widget(name: str):
    return {"name": name}

# TODO: add rate limiting middleware here
