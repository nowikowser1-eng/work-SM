from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import auth, contracts, admin
from app.db import init_db

app = FastAPI(title="Contract Builder MVP")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(contracts.router)
app.include_router(admin.router)

@app.on_event("startup")
def startup() -> None:
    init_db()
