from datetime import datetime, timezone
from pathlib import Path

from . import db, kontekst as kontekst_mod, samorazsirjanje


class Storitve:
    def __init__(self, aplikacija):
        self.aplikacija = aplikacija

    @property
    def kontekst(self):
        return self.aplikacija.kontekst

    def cas_zdaj(self):
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def shrani_sporocilo(self, vloga, vsebina, cas):
        db.dodaj_sporocilo(self.aplikacija.conn, self.aplikacija.seja_id, vloga, vsebina, cas)

    def zgodovina_seje(self):
        return db.zgodovina(self.aplikacija.conn, self.aplikacija.seja_id)

    def seznam_modulov(self):
        return list(samorazsirjanje._manifest().keys())

    def vir_modula(self, ime):
        return samorazsirjanje.vir_modula(ime)

    def install_module(self, ime, source):
        return samorazsirjanje.install_module(ime, source)

    def predloga(self, ime, opis):
        return samorazsirjanje.predloga(ime, opis)

    def dodaj_mapo(self, pot):
        return self.kontekst.dodaj_mapo(pot)

    def osvezi(self):
        self.aplikacija.osvezi()


class Aplikacija:
    def __init__(self):
        import customtkinter as ctk

        self.ctk = ctk
        self.kontekst = kontekst_mod.Kontekst()
        self.kontekst.nalozi_kanon()
        self.conn = db.povezi()
        self.seja_id = db.nova_seja(self.conn, "seja-0", datetime.now(timezone.utc).isoformat(timespec="seconds"))
        self.storitve = Storitve(self)

        self.root = ctk.CTk()
        self.root.title("PRETOČNICA — kontrolna enota")
        self.root.geometry("1100x650")

        self.sidebar = ctk.CTkFrame(self.root, width=280)
        self.sidebar.pack(side="left", fill="y", padx=8, pady=8)
        self.sidebar.pack_propagate(False)

        self.vsebina = ctk.CTkFrame(self.root)
        self.vsebina.pack(side="right", expand=True, fill="both", padx=8, pady=8)

        self.osvezi()

    def _pocisti(self, okvir):
        for otrok in okvir.winfo_children():
            otrok.destroy()

    def osvezi(self):
        ctk = self.ctk
        self._pocisti(self.sidebar)
        ctk.CTkLabel(self.sidebar, text="FUNKCIJE", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(10, 2))
        for ime, podatki in sorted(samorazsirjanje._manifest().items()):
            ctk.CTkButton(
                self.sidebar,
                text=f"{ime} (v{podatki.get('verzija', '?')})",
                command=lambda n=ime: self.odpri_modul(n),
            ).pack(fill="x", padx=10, pady=2)
        ctk.CTkLabel(self.sidebar, text="KONTEKSTI", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(14, 2))
        for ime, st in self.kontekst.seznam():
            ctk.CTkLabel(self.sidebar, text=f"{ime} ({st})", anchor="w").pack(fill="x", padx=10, pady=1)
        from tkinter import filedialog

        def dodaj():
            pot = filedialog.askdirectory(title="Izberi mapo s vsebinami")
            if pot:
                self.kontekst.dodaj_mapo(pot)
                self.osvezi()

        ctk.CTkButton(self.sidebar, text="+ Dodaj mapo …", command=dodaj).pack(fill="x", padx=10, pady=(10, 4))
        ctk.CTkButton(self.sidebar, text="+ Nov modul (urejevalnik)", command=lambda: self.odpri_modul("urejevalnik")).pack(fill="x", padx=10, pady=2)

    def odpri_modul(self, ime):
        self._pocisti(self.vsebina)
        try:
            modul = samorazsirjanje.nalozi(ime).Modul()
            modul.zagon(self.vsebina, self.storitve)
        except Exception as e:
            self.ctk.CTkLabel(
                self.vsebina, text=f"PADEC (modul '{ime}'): {type(e).__name__}: {e}"
            ).pack(padx=10, pady=10)

    def zazeni(self):
        self.root.mainloop()


def main():
    Aplikacija().zazeni()
