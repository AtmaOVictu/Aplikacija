# ⟨PRETOČNICA⟩ — lokalna namizna aplikacija

Python program z enim osnovnim oknom (kontrolna enota), ki teče lokalno na namizju.
Brez oblaka, brez API ključev, brez stroškov. Program zna sam sebe razširjati:
nove dele sebe (module) piše, preveri, varnostno kopira in naloži.

## Zagon

```bash
pip install -r requirements.txt
python -m pretocnica
```

## Zgradba

- `app.py` — kontrolno okno: seznam funkcij (modulov) in kontekstov na levi, aktivni modul na desni.
- `samorazsirjanje.py` — andon cikel: `py_compile` → backup → manifest → nalaganje; ob padcu: quarantine + poimenovan padec + obnova backupa.
- `kontekst.py` — nalaganje osnovnega kanona (`kanon/`) + poljubnih map (rekurzivno branje).
- `db.py` — SQLite zgodovina sej (`seje.db`).
- `moduli/` — register vseh delov aplikacije (`manifest.json` + `*.py`).
- `kanon/` — osnovni kanon (operativnost dosedanjega sistema).

## Samorazširjanje

1. Vgrajeni urejevalnik (modul `urejevalnik`): urediš kodo modula, klikneš »shrani (andon)«.
2. Ukaz v klepetu (modul `klepet`): `naredi modul <ime>: <opis>`.

Oba potka preverita sintakso, naredita backup, posodobita manifest in osvežita kontrolno okno.
Če se novi modul ne naloži, se premakne v `quarantine/` in aplikacija obnovi zadnjo delujočo različico.

## V1 ne počne

Brez klica modelov prek API ključev (opcijsko kasneje: lokalni Ollama), brez urnikov,
brez sinhronizacije v oblak.
