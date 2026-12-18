from pathlib import Path

from .samorazsirjanje import PREDALJNIKI

KANON = Path(__file__).parent / "kanon"


class Kontekst:
    def __init__(self):
        self.mape = []

    def nalozi_kanon(self):
        if KANON.is_dir():
            self.dodaj_mapo(KANON)

    def dodaj_mapo(self, pot):
        pot = Path(pot)
        datoteke = []
        for p in sorted(pot.rglob("*")):
            if p.is_file() and p.suffix.lower() in PREDALJNIKI and "__pycache__" not in p.parts:
                datoteke.append((str(p.relative_to(pot)), p.read_text(encoding="utf-8", errors="replace")))
        self.mape.append({"ime": pot.name, "pot": str(pot), "datoteke": datoteke})
        return len(datoteke)

    def seznam(self):
        return [(m["ime"], len(m["datoteke"])) for m in self.mape]

    def vsebina(self, max_znakov=20000):
        deli = []
        n = 0
        for m in self.mape:
            for rel, vseb in m["datoteke"]:
                delcek = f"### {m['ime']}/{rel}\n{vseb}\n"
                if n + len(delcek) > max_znakov:
                    deli.append(delcek[: max_znakov - n] + "\n[odrezano]")
                    return "\n".join(deli)
                deli.append(delcek)
                n += len(delcek)
        return "\n".join(deli)
