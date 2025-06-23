# Dockerfile
FROM python:3.9-slim

# Instalace závislostí pro MariaDB a build-essential
RUN apt-get update && apt-get install -y \
    libmariadb-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Nastavení pracovního adresáře
WORKDIR /app

# Kopírování requirements.txt
COPY requirements.txt /app/

# Instalace závislostí
RUN pip install --no-cache-dir -r requirements.txt

# Kopírování celé aplikace (včetně app.py a .env)
COPY app /app/

# Nastavení proměnné FLASK_APP
ENV FLASK_APP=app.py

# Spuštění aplikace (ať se spouští Flask přímo, včetně dev režimu)
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000", "--debug"]

