class Modul:
    ime = "korpus"
    opis = "Brskalnik po kontekstih: osnovni kanon + mape, ki jih dodaš."

    def zagon(self, parent, storitve):
        import customtkinter as ctk
        from tkinter import filedialog

        self.storitve = storitve
        zgornji = ctk.CTkFrame(parent)
        zgornji.pack(fill="x", padx=8, pady=8)
        ctk.CTkButton(zgornji, text="Dodaj mapo …", command=self.dodaj_mapo).pack(side="left", padx=(0, 6))
        self.obvestilo = ctk.CTkLabel(zgornji, text="")
        self.obvestilo.pack(side="left")
        spodnji = ctk.CTkFrame(parent)
        spodnji.pack(expand=True, fill="both", padx=8, pady=(0, 8))
        self.seznam = ctk.CTkTextbox(spodnji, width=320)
        self.seznam.pack(side="left", fill="y", padx=(0, 6))
        self.vsebina = ctk.CTkTextbox(spodnji, wrap="word")
        self.vsebina.pack(side="right", expand=True, fill="both")
        self.osvezi_seznam()

    def osvezi_seznam(self):
        self.seznam.delete("1.0", "end")
        for ime, st in self.storitve.kontekst.seznam():
            self.seznam.insert("end", f"{ime} ({st} datotek)\n")

    def dodaj_mapo(self):
        from tkinter import filedialog

        pot = filedialog.askdirectory(title="Izberi mapo s vsebinami")
        if not pot:
            return
        st = self.storitve.dodaj_mapo(pot)
        self.obvestilo.configure(text=f"dodana mapa: {st} datotek")
        self.osvezi_seznam()

    def rez(self):
        return f"modul {self.ime}: brskalnik po kontekstih"
