"""Školní úkolníček.

Spuštění:
    python init_db.py     (jen poprvé nebo po změně schema.sql / data.sql)
    python app.py         → otevřít http://127.0.0.1:5000
"""
import sqlite3
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
DATABAZE = Path(__file__).parent / "databaze.db"
import init_db

def get_db():
    
    db = sqlite3.connect(DATABAZE)
    db.row_factory = sqlite3.Row            # sloupce jménem: radek["nazev"]
    db.execute("PRAGMA foreign_keys = ON")  # bez toho SQLite cizí klíče nehlídá
    return db


@app.route("/")
def index():
    db = get_db()
    ukoly = db.execute(
        "SELECT ukoly.*, predmety.nazev FROM ukoly JOIN predmety ON ukoly.id_predmetu = predmety.id ORDER BY ukoly.id DESC"
    ).fetchall()
    db.close()
    return render_template("index.html", ukoly=ukoly)
    

@app.route("/ukoly", methods=["GET", "POST"])
def pridej_ukol():
    db = get_db()
    if request.method == "POST":
        ukol = request.form.get("ukol")
        datum = request.form.get("datum")
        stav = request.form.get("stav")
        id_predmetu = request.form.get("id_predmetu")

        if not ukol or not datum or not stav or not id_predmetu:
            db.close()
            abort(400, "Vyplňtě prosím všechna pole.")

        db.execute(
            "INSERT INTO ukoly (ukol, datum_odevzdani, splneno, id_predmetu) VALUES (?, ?, ?, ?)",
            (ukol, datum, stav, id_predmetu),
        )
        db.commit()
        db.close()
        return redirect(url_for("index"))

    db.close()
    return render_template("ukoly.html")



@app.route("/ukol/<int:ukol_id>")
def ukol(ukol_id):
    db = get_db()
    ukol = db.execute(
        "SELECT ukoly.*, predmety.nazev FROM ukoly "
        "JOIN predmety ON ukoly.id_predmetu = predmety.id "
        "WHERE ukoly.id = ?",
        (ukol_id,),
    ).fetchone()

    if ukol is None:
        db.close()
        abort(404)

    db.close()
    return render_template("index.html", ukoly=[ukol])




@app.route("/zebricek")
def zebricek():
    db = get_db()
    zebricek = db.execute(
        "SELECT COUNT(ukoly.id) AS pocet, predmety.ucitel FROM ukoly JOIN predmety ON ukoly.id_predmetu = predmety.id GROUP BY predmety.ucitel ORDER BY pocet DESC, predmety.ucitel ASC"
    ).fetchall()
    db.close()
    return render_template("zebricek.html", zebricek=zebricek)


if __name__ == "__main__":
    app.run(debug=True)
