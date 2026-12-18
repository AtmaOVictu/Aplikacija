class Modul:
    ime = "urejevalnik"
    opis = "Urejevalnik modulov: aplikacija sama spreminja svojo kodo (backup -> preveri -> naloži)."

    def zagon(self, parent, storitve):
        import customtkinter as ctk

        self.storitve = storitve
        zgornji = ctk.CTkFrame(parent)
        zgornji.pack(fill="x", padx=8, pady=8)
        self.izbor = ctk.CTkOptionMenu(zgornji, values=sorted(self.storitve.seznam_modulov()), command=self.nalozi_vir)
        self.izbor.pack(side="left", padx=(0, 6))
        ctk.CTkButton(zgornji, text="shrani (andon)", command=self.shrani).pack(side="left", padx=(0, 6))
        self.obvestilo = ctk.CTkLabel(zgornji, text="")
        self.obvestilo.pack(side="left")
        self.urejevalnik = ctk.CTkTextbox(parent, wrap="none")
        self.urejevalnik.pack(expand=True, fill="both", padx=8, pady=(0, 8))
        if self.izbor.get():
            self.nalozi_vir(self.izbor.get())

    def nalozi_vir(self, ime):
        self.urejevalnik.delete("1.0", "end")
        self.urejevalnik.insert("1.0", self.storitve.vir_modula(ime))

    def shrani(self):
        ime = self.izbor.get()
        if not ime:
            return
        ok, sporocilo = self.storitve.install_module(ime, self.urejevalnik.get("1.0", "end"))
        self.obvestilo.configure(text=sporocilo)
        self.storitve.osvezi()

    def rez(self):
        return f"modul {self.ime}: urejevalnik kode modulov"
