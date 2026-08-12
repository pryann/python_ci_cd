
# Alap image megadása, Python környezet létrehozása
FROM python:3.8-slim

# Munkakönyvtár beállítása a konténerben
WORKDIR /app

# A jelenlegi könyvtár tartalmának másolása a konténer munkakönyvtárába
COPY . .

# Szükséges csomagok telepítése
RUN pip install pytest pytest-cov

# Tesztek futtatása a build során
RUN pytest --cov=character_count --cov-fail-under=50

# Az alkalmazás futtatása
CMD ["python", "character_count.py", "example.txt"]