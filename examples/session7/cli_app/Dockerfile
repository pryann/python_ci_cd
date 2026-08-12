
# Használjunk egy hivatalos Python alap image-et
FROM python:3.8-slim

# Állítsuk be a munkakönyvtárat
WORKDIR /app

# Másoljuk be a teljes alkalmazást
COPY . /app

# Telepítsük a függőségeket (feltételezve, hogy a requirements.txt létezik)
RUN pip install --no-cache-dir -r requirements.txt

# Állítsuk be az entry point-ot a CLI alkalmazáshoz
CMD ["python", "cli_app/cli.py"]