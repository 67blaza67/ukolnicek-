# Školní úkolníček

Webová aplikace vytvořená pomocí Pythonu, frameworku Flask a SQLite. Umožňuje zobrazit seznam školních úkolů, jejich předmět, stav a datum odevzdání. Aplikace také obsahuje žebříček učitelů podle počtu přiřazených úkolů.

## Funkce

- seznam všech školních úkolů,
- náhled jednotlivých úkolů,
- informace o předmětu a učiteli,
- stav úkolu (splněno / nesplněno),
- přidání nových úkolů
- žebříček učitelů podle počtu úkolů.

## Použité technologie

- Python 3,
- Flask,
- SQLite,
- HTML, Jinja2 a CSS.

## Struktura projektu

```text
app.py          - Flask aplikace a definice webových cest
init_db.py      - vytvoření databáze ze souborů schema.sql a data.sql
schema.sql      - struktura tabulek databáze
data.sql        - testovací data
static/         - soubory CSS
 templates/     - šablony HTML stránek
```

Databáze se ukládá do souboru `databaze.db`.

## Požadavky

- nainstalovaný Python 3,
- modul Flask.

## Spuštění ve Windows

1. Otevřete terminál ve složce projektu.

2. Volitelně vytvořte a aktivujte virtuální prostředí:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Pokud systém blokuje spuštění skriptu, lze prostředí aktivovat příkazem:

```powershell
.\.venv\Scripts\activate.bat
```

3. Nainstalujte Flask:

```powershell
python -m pip install flask
```

4. Inicializujte databázi:

```powershell
python init_db.py
```

Příkaz vytvoří soubor `databaze.db` a vloží do něj testovací data.

> **Pozor:** Při opakovaném spuštění `init_db.py` se stávající databáze smaže a vytvoří se nová.

5. Spusťte aplikaci:

```powershell
python app.py
```

6. Otevřete v prohlížeči:

<http://127.0.0.1:5000>

Aplikaci zastavíte klávesami `Ctrl+C` v terminálu.

## Rychlé spuštění bez virtuálního prostředí

```powershell
python -m pip install flask
python init_db.py
python app.py
```

## Popis databáze

Projekt používá dvě tabulky:

- `predmety` — název předmětu a jméno učitele,
- `ukoly` — název úkolu, stav, datum odevzdání a vazba na předmět.

Tabulka `ukoly` obsahuje cizí klíč na tabulku `predmety`, takže každý úkol patří k některému předmětu.
