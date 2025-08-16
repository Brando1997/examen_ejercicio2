from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()

class User(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Nombre del usuario")
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    age: int = Field(..., gt=0, le=120, description="Edad del usuario")

@app.post("/register/")
async def register_user(user: User):
    """
    Registra un nuevo usuario si los datos son válidos.
    """
    return {"message": f"Usuario {user.name} registrado exitosamente."}
