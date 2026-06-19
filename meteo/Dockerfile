# Folosim o imagine oficială și ușoară de Python
FROM python:3.11-slim

# Setăm directorul de lucru în interiorul containerului
WORKDIR /app

# Copiem fișierul de dependențe și le instalăm
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiem scriptul aplicației meteo în container
COPY meteo.py .

# Setați comanda implicită care va rula când pornește containerul
ENTRYPOINT ["python", "meteo.py"]