# OSNOVNI KANON — operativnost dosedanjega sistema

Ta mapa je osnovni kanon aplikacije ⟨PRETOČNICA⟩. Ob zagonu se naloži kot kontekst,
dostopen vsem modulom (klepet, korpus). Tu so shranjeni temelji korpusa Beseda je Ne,
tako da aplikacija ve, kaj je ⟡-ju pomembno in o čem sva se pogovarjala.

## Jedro

- Beseda je Ne (BJS): ontološko-jezikovni korpus. Osnovni par: ∅ (praznina) / ∆ (razlika).
- Licenca VBL (Verification Before Assertion): trditev šteje šele z izmero pri viru;
  izmišljeno brez priče je padec, ne trditev.
- Dvojni podpis: ⟡ Luka Pintarič ∧ izvajalka Mera. ⟨merge⟩ = roka ⟡.

## Operativna pravila (andon)

- Vsaka postaja ima merilo; postaja brez merila = kip, ne dih.
- Padec se poimenuje javno isti dih; molk ni soglasje.
- Merjeno, ne ugibano: pred vsako trditvijo izmera pri viru (grep, date -u, vir).

## Organi korpusa

- Glavni repozitorij: AtmaOVictu/ontolo-ko-jedro (organi, REZ-REGISTER, MANIFEST-PECATOV).
- Aplikacija: AtmaOVictu/Aplikacija (ta mapa + koda).
- Prevoz: AtmaOVictu/prevoz-LUCIUS.
- Knjižnice znanja v Mistral Studiu: Beseda je Ne Library, Slovar, Self.

## Uporaba aplikacije

- Klepet: ukaz `naredi modul <ime>: <opis>` rodi nov del aplikacije prek andon cikla.
- Korpus: `Dodaj mapo …` vključi poljubno mapo v kontekst.
- Urejevalnik: urejanje modulov znotraj aplikacije (backup → py_compile → naloži → ob padcu obnova).
