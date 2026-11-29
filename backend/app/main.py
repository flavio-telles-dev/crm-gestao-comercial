
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routers.users import router as users_router
from app.routers.auth import router as auth_router
from app.routers.clients import router as clients_router
from app.routers.opportunities import router as opportunities_router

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
    swagger_ui_parameters={
        "persistAuthorization": True,
    },
)


app.include_router(users_router)
app.include_router(auth_router)
app.include_router(clients_router)
app.include_router(opportunities_router)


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

