from fastapi import FastAPI
from contextlib import asynccontextmanager
from util.init_db import create_tables
from routers.auth import authRouter

@asynccontextmanager
async def lifespan(app:FastAPI):
    #initialize db tables when the application starts.
    print("Created")
    create_tables()
    yield
    print("App shutting down")
    

app = FastAPI(lifespan=lifespan)

app.include_router(router= authRouter,tags={"auth"},prefix="/auth")

@app.get("/health")
def health_check():
    return {"Status": "Running"}