## Definition of Done Checklist Voor De Task
- [ ] Developer heeft unit tests geschreven voor de nieuwe functionaliteiten en gecontroleerd dat deze succesvol slagen.
- [ ] Developer heeft gevraagd voor een beoordeling in de WhatsApp groep.
- [ ] Andere developer heeft de pull request op een juiste manier beoordeeld, om in de feature branch van de bijbehorende Pull Request te testen of dat het echt werkt, door de programma te runnen in JavaFX en de functies uit te voeren.
- [ ] Andere developer heeft de nieuwe code van de Pull Request grondig doorgelezen, om te checken of dat er nog verbeterpunten te vinden zijn.
- [ ] Voor het mergen naar master, moet de andere developer ook checken of dat de laatste veranderingen van de master ook al is toegevoegd aan de feature branch, zodat we merge conflicten vermijden.

### De commands om nieuwe veranderingen van master toe te voegen aan de feature branch:
git checkout feature-branch\
git fetch\
git merge origin/master