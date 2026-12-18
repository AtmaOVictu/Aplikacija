import importlib.util
import json
import py_compile
import shutil
from pathlib import Path

MODULI = Path(__file__).parent / "moduli"
QUARANTINE = Path(__file__).parent / "quarantine"
MANIFEST = MODULI / "manifest.json"

PREDALJNIKI = (".md", ".txt", ".json", ".jsonl", ".py", ".yml", ".yaml", ".html", ".csv")


def _manifest():
    if not MANIFEST.exists():
        MODULI.mkdir(parents=True, exist_ok=True)
        MANIFEST.write_text("{}", encoding="utf-8")
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def _shrani_manifest(m):
    MANIFEST.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")


def predloga(ime, opis):
    return (
        "class Modul:\n"
        f'    ime = "{ime}"\n'
        f"    opis = {opis!r}\n"
        "\n"
        "    def zagon(self, parent, storitve):\n"
        "        import customtkinter as ctk\n"
        "        ctk.CTkLabel(parent, text=self.opis).pack(padx=10, pady=10)\n"
        "\n"
        "    def rez(self):\n"
        f'        return f"modul {{self.ime}}: {{self.opis}}"\n'
    )


def install_module(ime, source):
    MODULI.mkdir(parents=True, exist_ok=True)
    QUARANTINE.mkdir(parents=True, exist_ok=True)
    pot = MODULI / f"{ime}.py"
    varnostna = MODULI / f"{ime}.py.bak"
    tmp = MODULI / f".{ime}.tmp.py"
    tmp.write_text(source, encoding="utf-8")
    try:
        py_compile.compile(str(tmp), doraise=True)
    except py_compile.PyCompileError as e:
        tmp.unlink()
        return False, f"PADEC (sintaksa): {e}"
    if pot.exists():
        shutil.copy2(pot, varnostna)
    tmp.replace(pot)
    m = _manifest()
    m[ime] = {"file": f"{ime}.py", "verzija": m.get(ime, {}).get("verzija", 0) + 1}
    _shrani_manifest(m)
    try:
        nalozi(ime)
        return True, f"OK: modul '{ime}' v{m[ime]['verzija']} nalozen"
    except Exception as e:
        shutil.move(str(pot), QUARANTINE / f"{ime}.py")
        if varnostna.exists():
            shutil.copy2(varnostna, pot)
        m = _manifest()
        m.pop(ime, None)
        _shrani_manifest(m)
        return False, f"PADEC (nalaganje): {type(e).__name__}: {e} -> quarantine, backup obnovljen"


def nalozi(ime):
    m = _manifest()
    if ime not in m:
        raise KeyError(f"modul '{ime}' ni registriran")
    pot = MODULI / m[ime]["file"]
    spec = importlib.util.spec_from_file_location(f"pretocnica_mod_{ime}", pot)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def vsi_moduli():
    m = _manifest()
    rezultat = {}
    for ime in m:
        try:
            rezultat[ime] = nalozi(ime)
        except Exception:
            rezultat[ime] = None
    return rezultat


def vir_modula(ime):
    m = _manifest()
    return (MODULI / m[ime]["file"]).read_text(encoding="utf-8")
