# Specificație: Aplicație TODO List cu REPL în Linia de Comandă

## Prezentare Generală
O aplicație simplă în linie de comandă (CLI) scrisă în Python pentru gestionarea sarcinilor zilnice. Aplicația rulează într-o buclă continuă de tip REPL (Read-Eval-Print Loop) până când utilizatorul alege în mod explicit să iasă.

## Structura Datelor
Fiecare sarcină (task) trebuie salvată cu următoarele proprietăți:
- `id`: Un număr întreg unic (ID autoincrementat).
- `titlu`: Textul care descrie sarcina.
- `status`: Starea sarcinii (valori permise: "in_lucru" sau "rezolvat").
- `data_creare`: Data și ora la care a fost adăugată sarcina.

Toate datele trebuie salvate local într-un fișier numit `todo.json` în directorul rădăcină al proiectului, astfel încât sarcinile să nu se piardă la închiderea aplicației.

## Comenzi Suportate în REPL
După pornirea aplicației (`python todo.py`), utilizatorul va putea introduce următoarele comenzi:

1. `adauga <text_sarcina>` – Creează o nouă sarcină cu statusul "in_lucru".
2. `gata <id_sarcina>` – Marchează sarcina cu ID-ul respectiv ca fiind "rezolvat".
3. `sterge <id_sarcina>` – Șterge definitiv sarcina din listă.
4. `listeaza` – Afișează pe ecran toate sarcinile salvate, ordonate după ID.
5. `listeaza --zile <numar>` – Afișează doar sarcinile care au fost create în ultimele N zile.
6. `iesire` – Închide aplicația în siguranță și salvează datele.

## Gestionarea Erorilor
- Dacă utilizatorul introduce un ID care nu există (la `gata` sau `sterge`), aplicația va afișa: „Eroare: Nu există nicio sarcină cu ID-ul specificat.”
- Dacă se introduce o comandă necunoscută, se va afișa: „Comandă invalidă. Tastează 'listeaza' pentru a vedea sarcinile sau 'iesire' pentru a închide.”

## Verificare
Agentul AI trebuie să genereze un fișier de teste automate numit `test_todo.py`. Testele trebuie să verifice dacă parserul de comenzi REPL și funcțiile de adăugare/ștergere funcționează corect înainte de a finaliza implementarea.