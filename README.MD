Backend starten (FastAPI met Uvicorn)

Volg de onderstaande stappen om de FastAPI-backend op te starten.

1. Ga naar de backend map
cd backend

2. Maak en activeer de virtual environment
(Alleen nodig de eerste keer)
python -m venv venv

Windows (PowerShell):
.\venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

3. Installeer dependencies:
python -m pip install -r requirements.txt

4. Start de FastAPI server
uvicorn main:app --reload