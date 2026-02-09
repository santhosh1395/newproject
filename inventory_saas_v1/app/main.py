from fastapi import FastAPI

app = FastAPI(title="Inventory SaaS v1")


@app.get("/")
def health_check():
    return {"status": "ok"}
