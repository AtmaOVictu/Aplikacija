import sqlite3
from pathlib import Path

DB = Path(__file__).parent / "seje.db"


def povezi():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS seje (id INTEGER PRIMARY KEY, ime TEXT, cas TEXT)")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS sporocila ("
        "id INTEGER PRIMARY KEY, seja_id INTEGER, vloga TEXT, vsebina TEXT, cas TEXT)"
    )
    conn.commit()
    return conn


def nova_seja(conn, ime, cas):
    cur = conn.execute("INSERT INTO seje (ime, cas) VALUES (?, ?)", (ime, cas))
    conn.commit()
    return cur.lastrowid


def dodaj_sporocilo(conn, seja_id, vloga, vsebina, cas):
    conn.execute(
        "INSERT INTO sporocila (seja_id, vloga, vsebina, cas) VALUES (?, ?, ?, ?)",
        (seja_id, vloga, vsebina, cas),
    )
    conn.commit()


def zgodovina(conn, seja_id):
    return conn.execute(
        "SELECT vloga, vsebina, cas FROM sporocila WHERE seja_id=? ORDER BY id", (seja_id,)
    ).fetchall()
