
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.connection import (
    connect_to_mongodb,
    close_mongodb_connection,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongodb()
    yield
    await close_mongodb_connection()


app = FastAPI(
    title="CRM Gestão Comercial",
    description="API para gerenciamento de clientes, oportunidades e tarefas comerciais.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
async def home():
    return {
        "message": "CRM Gestão Comercial API",
        "status": "online",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
    }
