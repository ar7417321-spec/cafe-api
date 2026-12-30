import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, obtener_db
from main import app

engine_test = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine_test, autoflush=False, autocommit=False)


def override_obtener_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[obtener_db] = override_obtener_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def preparar_base_datos():
    Base.metadata.create_all(bind=engine_test)
    yield
    Base.metadata.drop_all(bind=engine_test)


def test_listar_items_vacio():
    respuesta = client.get("/items")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_crear_item_sin_token_falla():
    respuesta = client.post("/items", json={"nombre": "Latte", "precio": 50})
    assert respuesta.status_code == 401


def test_registro_login_y_crud_completo():
    res_reg = client.post("/registro", json={"username": "barista", "password": "secreto123"})
    assert res_reg.status_code == 201

    res_login = client.post("/login", data={"username": "barista", "password": "secreto123"})
    assert res_login.status_code == 200
    token = res_login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    res_crear = client.post(
        "/items",
        json={"nombre": "Capuchino", "precio": 60, "disponible": True},
        headers=headers,
    )
    assert res_crear.status_code == 201
    cafe_id = res_crear.json()["id"]

    res_put = client.put(
        f"/items/{cafe_id}",
        json={"nombre": "Capuchino Grande", "precio": 75, "disponible": True},
        headers=headers,
    )
    assert res_put.status_code == 200
    assert res_put.json()["precio"] == 75

    res_del = client.delete(f"/items/{cafe_id}", headers=headers)
    assert res_del.status_code == 200
