import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# En producción esto va en una variable de entorno secreta
CLAVE_SECRETA = os.getenv("SECRET_KEY", "cambia_esta_clave_por_una_muy_larga_y_secreta")
ALGORITMO = "HS256"
MINUTOS_EXPIRACION = 60

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# 1. Tritura la contraseña antes de guardarlo en DB
def hashear_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


# 2. Compara la contraseña escrita antes de guardarla en DB
def verificar_password(password_plana: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password_plana.encode("utf-8"), password_hash.encode("utf-8"))


# 3. crea la pulsera VIP (token JWT) con fecha de vencimiento
def crear_token(username: str) -> str:
    expiracion = datetime.now(timezone.utc) + timedelta(minutes=MINUTOS_EXPIRACION)
    datos = {"sub": username, "exp": expiracion}
    return jwt.encode(datos, CLAVE_SECRETA, algorithm=ALGORITMO)


# 4. Guardia que revisa el token en las rutas protegidas
def obtener_usuario_actual(token: str = Depends(oauth2_scheme)) -> str:
    try:
        payload = jwt.decode(token, CLAVE_SECRETA, algorithms=[ALGORITMO])
        username: str | None = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido")
        return username
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido o expirado"
        )
