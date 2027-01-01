FROM python:3.12-slim
WORKDIR /app

#copia e instalación de las dependencias para aprovechar la caché

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copia del resto del proyecto
COPY . .

#Exposición del puerto y ejecutamos migraciones + servidor
EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && uvicorn main:app --host 0.0.0.0 --port 8000"]