# 🚀 Project Setup

## 🐳 Starten met Docker (aanbevolen)

De makkelijkste manier om het project te starten:

1. Maak een .env bestand aan in de root:
MYSQL_ROOT_PASSWORD=supersecret
MYSQL_DATABASE=sparky_db

DB_HOST=db
DB_USER=root
DB_PASSWORD=supersecret
DB_NAME=sparky_db
2. Start het project:
docker compose up --build
3. Toegang tot de applicatie:
Frontend: http://localhost:8080
Backend: http://localhost:8000

## 🗄️ Verbinden met de database (MySQL Workbench)

Je kunt de database bekijken via MySQL Workbench.

### 🔧 Nieuwe connectie aanmaken

Vul de volgende gegevens in:

Connection Name: sparky-db (of een naam naar keuze)
Hostname: 127.0.0.1
Port: 3307
Username: root
Password: (gebruik de waarde uit je .env, bijvoorbeeld supersecret)

Klik daarna op Test Connection en vervolgens op OK.

Na het verbinden kun je de database `sparky_db` openen en de tabellen bekijken.

## 🖥️ Handmatig starten (zonder Docker)

Gebruik dit alleen als je Docker niet gebruikt.

Frontend (Vue)
cd frontend
npm install
npm run dev

Frontend draait op:
http://localhost:8080

Backend (FastAPI)
cd backend
python -m venv venv

Windows:

.\venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

Backend draait op:
http://localhost:8000

## Code documentatie Richtlijnen

### Doel
Om de code zo makkelijk mogelijk voor iedereen te begrijpen, moet alle onduidelijke of complexe code voorzien zijn van comments.
Dit geld voor zowel frontend als de backend.

### Vereisten per klasse
Elke klasse moet de volgende informatie hebben:
- Wat de klasse doet
- Welke belangrijke gegevens (**input**) de klasse nodig heeft
- Wat de klasse oplevert via haar methodes (**output**)

### Code kwaliteitchecks
Om de codekwaliteit te waarborgen gebreuken we de volgende plugins:
- MyPy: controleert typefouten
- Pylint: controleert codekwaliteit en structuur