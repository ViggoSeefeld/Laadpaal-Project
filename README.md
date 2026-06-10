# Frontend starten (VueJS)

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

# Backend starten (FastAPI)

Volg de onderstaande stappen om de FastAPI-backend op te starten.

Ga naar de backend map
cd backend

Maak en activeer de virtual environment
(Alleen nodig de eerste keer)
python -m venv venv

Windows (PowerShell):
.\venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

Installeer dependencies:
(Alleen nodig de eerste keer)
python -m pip install -r requirements.txt

Start de FastAPI server
python -m project.main

# Gebruik van een database met MySQL Workbench

Installeer MySQL Workbench via https://dev.mysql.com/downloads/workbench/

Als je de programma hebt geopend, klik op het "+" symbool naast "MySQL Connections" om een nieuwe connectie aan te maken.

In de "Connection Name" voer je de juiste container naam in: sparky_db

De port verander je van 3306 naar 3307

In de password veld voer je de wachtwoord in dat in het .env bestand staat (DB_PASSWORD)

Controleer als laatst of de Docker-container actief is

Klik tenslotte op "Test Connection" om te controleren of de verbinding succesvol is ingesteld.

# Code documentatie Richtlijnen

## Doel
Om de code zo makkelijk mogelijk voor iedereen te begrijpen, moet alle onduidelijke of complexe code voorzien zijn van comments.
Dit geld voor zowel frontend als de backend.

## Vereisten per klasse
Elke klasse moet de volgende informatie hebben:
- Wat de klasse doet
- Welke belangrijke gegevens (**input**) de klasse nodig heeft
- Wat de klasse oplevert via haar methodes (**output**)

## Code kwaliteitchecks
Om de codekwaliteit te waarborgen gebreuken we de volgende plugins:
- MyPy: controleert typefouten
- Pylint: controleert codekwaliteit en structuur