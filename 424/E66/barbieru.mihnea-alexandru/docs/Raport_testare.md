# Raport de testare · E66 v1.0

## Mediu și rezultat

Linux x86_64, CPython 3.14.3, pandas 3.1.2, Matplotlib 3.11.2, Flask 3.1.3, pytest 9.2.0. Comanda executată din directorul studentului: python -m pytest -v. Jurnalul integral se află în pytest.txt.

| Grup | Rezultat | Comportament verificat |
|---|---:|---|
| Clase și instanțe | 4 trecute | Constructor, moștenire, copie a taskurilor, actualizare salariu, filtrare, contoare și ieșirea exactă a managerului |
| Date și grafice | 7 trecute | Amprentă CSV, lipsuri, anomalii, serii, indici, valori, etichete, culori, marker și erori la import |
| Web | 6 trecute | Dashboard, căutare, zero rezultate, 3 PNG, descărcări și răspuns 404 |
| Total | 17 trecute | 0 eșecuri |

## Verificări suplimentare executate

- PDF–CSV: conversie cu Poppler, apoi extracție independentă a cuvintelor și reconstrucție prin coordonate cu PyMuPDF. Comparație textuală exactă a antetului și a celor 169 × 4 câmpuri pe șase pagini. Rânduri pe pagină: 32, 33, 33, 33, 33, 5.
- Calorii lipsă la 18, 28, 92, 119 și 142. Puls > MaxPuls la 23 (130 > 101) și 89 (129 > 103). Numerotare de la 1 fără antet.
- Consolă: rularea problemei 1 afișează poziția Team Lead, contoarele 2 și 2, un manager și un task.
- Tkinter, afișaj X11 virtual: deschidere și selectare a celor patru taburi, 169 rânduri în Treeview, activare/dezactivare zoom și salvare prin toolbar cu alegerea automată a unui fișier temporar. S-a verificat semnătura PNG. Punctul de intrare al problemei 2 a generat cele trei fișiere în exports/.
- Chromium cu server Flask local: 169 rânduri în tabel, un rezultat pentru 409.1, capturi reale la 1360 × 1000 și 390 × 844. La 390 px conținutul paginii încape în lățimea ferestrei.
- Pentru ținta Windows x64, pip a descărcat distribuții binare pentru CPython 3.14 și pachetele proiectului. Execuția locală a avut loc pe Linux. Listarea din Actions va fi disponibilă după primul push.

## Repetare pe calculatorul studentului

Rulează comenzile din README. Verifică rezultatul pytest, instalarea Tcl/Tk, redarea diacriticelor, zoom prin trasarea unui dreptunghi, dialogul nativ de salvare și deschiderea fișierului salvat. Verifică accesul profesorului la ambele linkuri după publicare.
