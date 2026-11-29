from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel

from app.database import conexion

router = APIRouter(prefix="/socios", tags=["Socios"])


class Socio(BaseModel):
    id: int
    nombre: str
    apellidos: str
    email: str
    telefono: str | None
    fecha_alta: date
    activo: bool


@router.get("", response_model=list[Socio])
def listar_socios():
    with conexion() as db:
        return db.execute("""
            SELECT id, nombre, apellidos, email, telefono, fecha_alta, activo
            FROM gofit.socios
            ORDER BY id
        """).fetchall()
