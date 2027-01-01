from fastapi import Depends, FastAPI, HTTPException  # Es el framework de la aplicación
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, ConfigDict  # es la validacion. Esquemas de entrada y salida
from sqlalchemy import select
from sqlalchemy.orm import Session

from auth import crear_token, hashear_password, obtener_usuario_actual, verificar_password
from database import obtener_db
from models import CafeDB, UsuarioDB

app = FastAPI()

# ---Asignación de usuario_id al crear un café:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---ESQUEMAS---
class UsuarioCrear(BaseModel):
    username: str
    password: str


# Esquema de entrada (lo que envia el cliente)
class ItemCrear(BaseModel):
    nombre: str
    precio: float
    disponible: bool = True


# Esquema de salida (lo que devuelve a API, ya con su ID)
class ItemRespuesta(ItemCrear):
    id: int
    model_config = ConfigDict(from_attributes=True)
    usuario_id: int | None = None


# ---AUTENTICACIÓN---
@app.post("/registro", status_code=201)
def registrar_usuario(datos: UsuarioCrear, db: Session = Depends(obtener_db)):
    existe = db.scalar(select(UsuarioDB).where(UsuarioDB.username == datos.username))
    if existe:
        raise HTTPException(status_code=400, detail="Ese usuario ya existe")
    nuevo_usuario = UsuarioDB(
        username=datos.username, password_hash=hashear_password(datos.password)
    )
    db.add(nuevo_usuario)
    db.commit()
    return {"mensaje": f"Usuario '{datos.username}' creado correctamente"}


@app.post("/login")
def iniciar_seson(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(obtener_db)
):
    usuario = db.scalar(select(UsuarioDB).where(UsuarioDB.username == form_data.username))
    if not usuario or not verificar_password(form_data.password, usuario.password_hash):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")
    token = crear_token(usuario.username)
    return {"access_token": token, "token_type": "bearer"}


# ---CRUD DE CAFÉS---
# 1. READ (Leer todos)[publica, cualquiera puede ver el menú]
@app.get("/items", response_model=list[ItemRespuesta])
def listar_items(
    buscar: str | None = None, skip: int = 0, limit: int = 10, db: Session = Depends(obtener_db)
):
    consulta = select(CafeDB)
    if buscar:
        # ilike busca concidencias sin importar mayúsculas o minusculas
        consulta = consulta.where(CafeDB.nombre.ilike(f"%{buscar}%"))
    consulta = consulta.offset(skip).limit(limit)
    return db.scalars(select(CafeDB)).all()


# 2. CREATE (Crear uno nuevo)[protegida, exige token_JWT válido]
@app.post("/items", response_model=ItemRespuesta, status_code=201)
def crear_item(
    datos: ItemCrear,
    db: Session = Depends(obtener_db),
    usuario_actual: str = Depends(obtener_usuario_actual),
):
    usuario = db.scalar(select(UsuarioDB).where(UsuarioDB.username == usuario_actual))
    nuevo_cafe = CafeDB(
        nombre=datos.nombre,
        precio=datos.precio,
        disponible=datos.disponible,
        usuario_id=usuario.id,
    )
    db.add(nuevo_cafe)
    db.commit()
    db.refresh(nuevo_cafe)
    return nuevo_cafe


# 3. UPDATE (actualizar por ID)
@app.put("/items/{item_id}", response_model=ItemRespuesta)
def actualizr_item(
    item_id: int,
    datos: ItemCrear,
    db: Session = Depends(obtener_db),
    usuario_actual: str = Depends(obtener_usuario_actual),
):
    cafe = db.get(CafeDB, item_id)
    if not cafe:
        raise HTTPException(status_code=404, detail="Café no encontrado")
    cafe.nombre = datos.nombre
    cafe.precio = datos.precio
    db.commit()
    db.refresh(cafe)
    return cafe


# 4. DELETE (Borrar por ID)
@app.delete("/items/{item_id}")
def eliminar_item(
    item_id: int,
    db: Session = Depends(obtener_db),
    usuario_Actual: str = Depends(obtener_usuario_actual),
):
    cafe = db.get(CafeDB, item_id)
    if not cafe:
        raise HTTPException(status_code=404, detail="Café no encontrado")
    db.delete(cafe)
    db.commit()
    return {"mensaje": f"Café con id {item_id} eliminado"}
