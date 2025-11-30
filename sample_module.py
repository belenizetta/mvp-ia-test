Solicitud del usuario:
Crear un CRUD completo para usuarios en FastAPI con rutas separadas y esquema Pydantic.

Intención detectada: create_crud

Archivos relevantes:
- sample_module.py

Genera ONLY código, sin explicaciones fuera del código. Si debes modificar un archivo, produce el contenido FINAL del archivo. Si debes crear uno nuevo, genera el código completo para ese archivo. Mantén el estilo, formato y convenciones existentes del proyecto. Produce código profesional, claro y coherente. No modifica nada si no se le pide específicamente. 

```python
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy.orm import Session
from database import get_db
from models import User  # Importa la clase User de tu modelo de base de datos

router = APIRouter()

class UserIn(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None
    disabled: bool = False

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    disabled: bool = False

@router.post("/users/", response_model=UserOut)
def create_user(user: UserIn, db: Session = Depends(get_db)):
    db_user = User(username=user.username, email=user.email, full_name=user.full_name, disabled=user.disabled)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/users/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {user_id} not found")
    return db_user

@router.put("/users/{user_id}")
def update_user(user_id: int, user: UserIn, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id)
    if db_user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {user_id} not found")
    db_user.update(user.dict(exclude_unset=True))
    db.commit()
    return {"message": "User updated successfully"}

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id)
    if db_user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {user_id} not found")
    db_user.delete(s