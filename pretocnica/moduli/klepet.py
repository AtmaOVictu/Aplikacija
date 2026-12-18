class Modul:
    ime = "klepet"
    opis = "Seja: klepet s kontekstom kanona. Ukaz 'naredi modul <ime>: <opis>' rodi nov del aplikacije."

    def zagon(self, parent, storitve):
        import customtkinter as ctk

        self.storitve = storitve
        self.zgodovina = ctk.CTkTextbox(parent, wrap="word")
        self.zgodovina.pack(expand=True, fill="both", padx=8, pady=(8, 4))
        vrstica = ctk.CTkFrame(parent)
        vrstica.pack(fill="x", padx=8, pady=(0, 8))
        self.vnos = ctk.CTkEntry(vrstica, placeholder_text="sporocilo ali ukaz …")
        self.vnos.pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.vnos.bind("<Return>", lambda _e: self.poslji())
        ctk.CTkButton(vrstica, text="poslji", width=90, command=self.poslji).pack(side="right")
        for vloga, vsebina, cas in storitve.zgodovina_seje():
            self._dodaj(vloga, vsebina, cas)

    def _dodaj(self, vloga, vsebina, cas):
        self.zgodovina.insert("end", f"[{cas}] {vloga}: {vsebina}\n")
        self.zgodovina.see("end")

    def poslji(self):
        besedilo = self.vnos.get().strip()
        if not besedilo:
            return
        self.vnos.delete(0, "end")
        cas = self.storitve.cas_zdaj()
        self.storitve.shrani_sporocilo("uporabnik", besedilo, cas)
        self._dodaj("uporabnik", besedilo, cas)
        if besedilo.lower().startswith("naredi modul "):
            ukaz = besedilo[len("naredi modul "):].strip()
            ime, _, opis = ukaz.partition(":")
            ime = ime.strip().replace(" ", "_")
            opis = opis.strip() or ukaz.strip()
            ok, sporocilo = self.storitve.install_module(ime, self.storitve.predloga(ime, opis))
            self.storitve.shrani_sporocilo("aplikacija", sporocilo, self.storitve.cas_zdaj())
            self._dodaj("aplikacija", sporocilo, self.storitve.cas_zdaj())
            self.storitve.osvezi()
        else:
            odgovor = "shranjeno v sejo (v1 brez modela — delovno okolje)"
            self.storitve.shrani_sporocilo("aplikacija", odgovor, self.storitve.cas_zdaj())
            self._dodaj("aplikacija", odgovor, self.storitve.cas_zdaj())

    def rez(self):
        return f"modul {self.ime}: klepet s kontekstom"
