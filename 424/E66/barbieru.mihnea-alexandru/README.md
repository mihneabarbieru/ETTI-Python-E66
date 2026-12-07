# Tema de parcurs - Python E66

## Date student

- Nume: Barbieru Mihnea-Alexandru
- Facultate: ETTI
- Anul II, grupa 424
- Echipa: E66

## Descriere

Proiectul cuprinde cele două probleme din tema de parcurs:
implementarea claselor Employee și Manager, respectiv
prelucrarea și reprezentarea grafică a datelor dintr-un
fișier CSV.

Parametrii individuali sunt X = 16 și Y = 8.

## Instalare

Pentru rularea proiectului este necesar Python 3.14.3.

Din terminalul deschis în directorul proiectului se
execută următoarele comenzi:

    py -m venv .venv

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Rulare

Problema 1:

    .\.venv\Scripts\python.exe -m 1.team

Problema 2:

    .\.venv\Scripts\python.exe -m 2.plots

Interfața web Flask:

    .\.venv\Scripts\python.exe app.py

Aplicația web poate fi accesată la:
http://127.0.0.1:5000

Interfața desktop Tkinter:

    .\.venv\Scripts\python.exe desktop.py

Rularea testelor:

    .\.venv\Scripts\python.exe -m pytest -v

## Structura proiectului

- 1/ - Clasele Employee și Manager.
- 2/ - Prelucrarea datelor și realizarea graficelor.
- tests/ - Teste automate.
- templates/ - Structura interfeței web.
- static/ - Stilizarea interfeței web.
- exports/ - Graficele în format PNG.
- original/ - Materialele inițiale ale temei.
- docs/ - Documentație și raport de testare.

## Testare

Proiectul a fost verificat pe Windows cu Python 3.14.3.
Toate cele 17 teste automate au trecut cu succes.
Testele au fost executate și prin GitHub Actions.

## Documentație și referințe

[Documentație tehnică](docs/Documentatie_E66_v1.pdf)

[Raport de testare](docs/Raport_testare.md)

[Repository GitHub](https://github.com/mihneabarbieru/ETTI-Python-E66)

Resursele bibliografice și contribuția ChatGPT sunt
prezentate în documentația tehnică.