# Alap image: használjunk egy hivatalos Python image-et
FROM python:3.13-slim

# Állítsuk be a munkakönyvtárat
WORKDIR /app


# (Opcionális) Ha vannak függőségek, másoljuk be a requirements.txt-t és telepítsük őket
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Másoljuk be az alkalmazás fájlokat az image-be
COPY app.py .

# Alapértelmezett parancs futtatása a konténer indításakor
CMD ["python", "app.py"]