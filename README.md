# cafe-api -- FastAPI + PostgreSQL

API RESTful comleta para la gestión de un menú de cafeteria con autentificación de usuarios, migraciones de base de datos, pruebas automatizadas, integración continua y despliegue en la nube.

**Demo en vivo (Swagger UI):** [https://onrender.com](https://onrender.com)

---

## Tecnologías Utilizadas

* **Backend:** python 3.12+, FastAPI, Pydantic v2
* **Base de datos y ORM:** SQLAlchemy 2.0, Alembic (SQLite en desarrollo / PostgreSQL en producción)
* **Seguridad:** Autenticación con JWT (`PyJWT`) y contraseñas cifradas con `bcrypt`
* **Calidad y Testing:** `pytest`, `TestClient` y `Ruff`
* **DevOps y Despliegue:** Docker, Docker Compose, Github Actions (CI) y Render
* **Frontend:** Interfaz cliente ligera en HTML5 y JavaScript (`fetch`)

---

## Funcionalidades principales

* **CRUD completo de bebidad (`/items`):** crear, listar, actualizar y eliminar productos.
* **Búsqueda y paginación:** Filtrado insensible a mayúsculas (`?buscar=...`) y paginación (`?skip=0&limit=10`).
* **Autenticación y permisos:** Registro (`/registro`) e inicio de sesión (`/login`) con tokens Bearer; solo usuario autenticados pueden modificar el menú, registrando su `usuario_id`.
* **Documentación interactiva:** Generada automaticamente en `/docs`

---

## Cómo ejecutarlo en local

### Opción A: Con entorno virtual de Python
1. Clona el repositorio y entra a la carpeta:
   ```bash
   git clone https://github.com
   cd cafe-api
   ```
2. Crea y activa el entorno virtual e instala dependencias:
   ```bash
   python -m venv .venv
   # En Windows: .venv\Scripts\activate
   # En Mac/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Aplica las migraciones y enciende el servidor:
   ```bash
   alembic upgrade head
   fastapi dev main.py
   ```

### Opción B: Con Docker (un solo comando)
```bash
docker compose up --build
```
Abre `http://127.0.0` en tu navegador (o abre `index.html` para usar la interfaz visual).

---

## 🧪 Pruebas y calidad de código

```bash
ruff check .
ruff format --check .
pytest -v
```
