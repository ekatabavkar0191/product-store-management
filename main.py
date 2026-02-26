from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Product Store API is running"}
