import logging

import psycopg
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app import clases, entrenadores, inscripciones, membresias, socios
from app.database import conexion

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
app = FastAPI(title="GoFit API", description="API REST para la gestión de un gimnasio", version="1.0.0")

for modulo in (socios, membresias, entrenadores, clases, inscripciones):
    app.include_router(modulo.router)


@app.exception_handler(psycopg.OperationalError)
def conexion_fallida(request: Request, error: psycopg.OperationalError):
    logger.warning("PostgreSQL no disponible")
    return JSONResponse({"detail": "Base de datos no disponible"}, status_code=503)


@app.exception_handler(psycopg.Error)
def consulta_fallida(request: Request, error: psycopg.Error):
    logger.error("Error en una consulta PostgreSQL")
    return JSONResponse({"detail": "Error interno de base de datos"}, status_code=500)


@app.get("/health", tags=["Estado"])
def health():
    return {"estado": "ok", "aplicacion": "GoFit"}


@app.get("/health/db", tags=["Estado"])
def health_db():
    with conexion() as db:
        db.execute("SELECT 1").fetchone()
    return {"estado": "ok", "base_datos": "conectada"}
