from fastapi import FastAPI
from app.api.v1 import user_routes

app = FastAPI(title="ShopFlow ERP Backend v1")

app.include_router(user_routes.router, prefix="/api/v1/users", tags=["users"])


@app.get("/")
def root():
    return {"message": "ShopFlow ERP Backend running"}
