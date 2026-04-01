## Frontend starten (VueJS)

Volg de onderstaande stappen om de Vue frontend op te starten.

Ga naar de frontend map
cd frontend

Installeer dependencies
(Alleen nodig de eerste keer)
npm install

Start de development server
npm run dev

Open de applicatie in je browser
Vue draait op port 8080:
http://localhost:8080

## Backend starten (FastAPI met Uvicorn)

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

## Code documentatie Richtlijnen

# Doel
Om de code zo makkelijk mogelijk voor iedereen te begrijpen, moet alle onduidelijke of complexe code voorzien zijn van comments.
Dit geld voor zowel frontend als de backend.

# Vereisten per klasse
Elke klasse moet de volgende informatie hebben:
- Wat de klasse doet
- Welke belangrijke gegevens (**input**) de klasse nodig heeft
- Wat de klasse oplevert via haar methodes (**output**)

# Code kwaliteitchecks
Om de codekwaliteit te waarborgen gebreuken we de volgende plugins:
- MyPy: controleert typefouten
- Pylint: controleert codekwaliteit en structuur