# Gebruik een snelle, lichte Python versie
FROM python:3.11-slim

# Zet de werkmap in de container
WORKDIR /app

# Kopieer de requirements en installeer ze
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopieer de rest van de backend code
COPY . .

# Vertel Docker dat FastAPI op poort 8000 draait
EXPOSE 8000

# Start de FastAPI server
CMD ["uvicorn", "project.main:app", "--host", "0.0.0.0", "--port", "8000"]