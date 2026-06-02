# Path van schrijven en uitvoeren tests:

In de folder backend/tests worden de bestanden aangemaakt waarin je unit tests wilt schrijven.

Om de testbestand uit te voeren moet je in de backend folder (NIET backend/tests) de volgende commando uitvoeren:
```bash
py -m pytest tests/test_example.py.
```

Om de methode correct te importeren vanuit de routes folder, moet je eerst project.routes vóór de bestandsnaam zetten. Bijvoorbeeld: 
```bash
from project.routes.evboxes import get_evboxes.
```
![Pytest voorbeeld](backend/pytest_example.png)