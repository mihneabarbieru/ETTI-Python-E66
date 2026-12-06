# Analiza sesiunilor · E66 · v1.0

Barbieru Mihnea-Alexandru · ETTI · anul II · grupa 424 · rezolvare individuală cu asistență AI.

## Instalare pe Windows

Extrage arhiva complet. În VS Code deschide directorul care conține acest README și app.py, apoi Terminal → New Terminal (PowerShell). Ai nevoie de CPython 3.14.3 pe 64 de biți cu Tcl/Tk și pip, plus internet pentru prima instalare. Comenzile folosesc direct interpretorul mediului virtual, inclusiv atunci când politica PowerShell restricționează activarea prin script.

```powershell
py -3.14 --version
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tkinter
```

Ultima comandă deschide fereastra de verificare Tk. Închide-o, apoi selectează în VS Code „Python: Select Interpreter” și alege interpretorul din .venv. Dacă lipsește comanda py, folosește python după ce ai verificat versiunea cu python --version. Dacă lipsește Tk, modifică instalarea Python pentru a include Tcl/Tk.

## Rulare

Execută separat comenzile din același director. Pentru Flask deschide http://127.0.0.1:5000 și oprește serverul cu Ctrl+C. Pentru ferestrele native, închide fereastra pentru a reveni la terminal.

```powershell
.\.venv\Scripts\python.exe -m 1.team
.\.venv\Scripts\python.exe -m 2.plots
.\.venv\Scripts\python.exe app.py
.\.venv\Scripts\python.exe desktop.py
.\.venv\Scripts\python.exe -m pytest -v
```

Problema 1 afișează angajatul Alin, poziția Team Lead, contoarele 2 / 2 și managerul cu un task. Problema 2 deschide cele trei grafice și scrie exports/toate.png, primele.png și ultimele.png. În desktop selectează lupa, trasează un dreptunghi, revino cu Home și folosește discheta pentru salvare. CSV-ul descărcat din dashboard conține toate rândurile inclusiv când căutarea este activă. Repornește Flask după o modificare a CSV-ului.

## Livrare și materiale

- 1/ conține clasele și demonstrația, 2/ conține CSV-ul, selecțiile și reprezentările grafice.
- config.py păstrează parametrii. app.py folosește templates/ și static/. desktop.py pornește interfața nativă.
- original/ conține copiile integrale ale materialelor profesorului. docs/ conține documentația, ghidul oral, raportul, jurnalul pytest și capturile. exports/ conține figurile PNG.
- Directorul studentului este 424/E66/barbieru.mihnea-alexandru. În enunț, 420E este un exemplu de grupă. Directoarele auxiliare completează structura cerută.
- Workflow-ul Actions și .gitignore se află la rădăcina depozitului, deasupra grupei. Arhiva include și E66-v1.bundle pentru restaurarea commiturilor.
- Link GitHub: de completat după publicare. Link conversație ChatGPT: de completat după partajare. Documentația PDF are două câmpuri completabile pe ultima pagină.

## Publicare pe GitHub cu istoricul real

1. Instalează Git pentru Windows. Din directorul în care ai extras arhiva (unde se află E66-v1.bundle), rulează comenzile de mai jos. Folosește copia clonată pentru publicare.
2. Creează în contul tău GitHub un repository gol. Alege vizibilitatea ținând cont că materialele profesorului și numele tău sunt incluse. Copiază URL-ul HTTPS real.
3. Execută al doilea bloc și lipește URL-ul când ți se cere. Remote-ul origin creat la clonare indică inițial fișierul bundle.
4. Verifică branch-ul în GitHub și rezultatul din Actions → Teste E66. Înlocuiește câmpurile de link din README și PDF cu URL-urile reale, salvează și comite actualizările înainte de predare.

```powershell
git clone -b barbieru-mihnea-alexandru ./E66-v1.bundle E66-repo
cd E66-repo
git branch --show-current
git log --oneline
```

```powershell
$url = Read-Host "URL-ul HTTPS al repository-ului creat"
git remote set-url origin $url
git push -u origin barbieru-mihnea-alexandru
```

Pentru folderul Shared copiază structura grupei conform enunțului. Dacă platforma facultății folosește indicativul oficial 424E, confirmă denumirea la încărcare.
