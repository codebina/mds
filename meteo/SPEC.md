# Specificație: Aplicație Meteo în Linia de Comandă (CLI)

## Prezentare Generală
O aplicație în linie de comandă scrisă în Python care preia și afișează în timp real datele meteo pentru un oraș specificat de utilizator.

## Cerințe Tehnice și API
- Aplicația va folosi serviciul gratuit `wttr.in` (nu necesită cheie API) sau OpenWeatherMap pentru a prelua datele.
- Se va folosi librăria `requests` din Python pentru interogarea HTTP.

## Funcționalități și Comenzi
Aplicația trebuie să accepte argumente direct din terminal:
1. `python meteo.py <nume_oras>` -> Afișează temperatura curentă, starea vremii (ex: senin, ploaie) și umiditatea pentru orașul respectiv.
2. `python meteo.py --prognoza <nume_oras>` -> Afișează o prognoză simplă pentru următoarele 3 zile.

## Gestionarea Erorilor
- Dacă orașul nu este găsit, se va afișa: „Eroare: Orașul nu a fost găsit. Verifică dacă ai scris corect.”
- Dacă nu există conexiune la internet, se va afișa: „Eroare: Nu s-a putut stabili conexiunea cu serviciul meteo.”

## Verificare
Agentul trebuie să creeze un fișier de teste `test_meteo.py` folosind `unittest.mock` pentru a simula răspunsurile API-ului, asigurându-se că logica codului funcționează corect.