# Doplnění dokumentů přijatých z fronty kandidátů (issue #49)

## 1. Co řešíme

Kandidát přijatý na stránce `/admin/candidates` se stane dokumentem jen s údaji z fronty: označením, názvem,
typem, původcem, adresou a oblastí. Chyběl mu plný text, popis, vydání a platnost verze, podtyp aktu EU,
klíčová slova a vazby na ostatní dokumenty. Dokumenty z podkladových rešerší tyto údaje mají, protože je
doplnily jednorázové běhy nástrojů. K 28.11.2026 se to týkalo 84 dokumentů, mezi nimi předpisů z tabulek
MPO a CDV.

## 2. Řešení

Dávka `src/tools/complete_documents.py` spustí existující nástroje v pořadí, v němž na sobě závisejí:

| Krok | Nástroj | Co doplní |
|---|---|---|
| 1 | `fetch_fulltext.py --only`, `extract_fulltext.py --only`, `sync_fulltext_paths.py --fill` | plný a vyčištěný text přijatého předpisu |
| 2 | `check_validity.py --no-sheet` | stav platnosti a číslo CELEX nového aktu EU (potřebují je kroky 3 a 5) |
| 3 | `backfill_eu_act_subtype.py` | podtyp aktu EU pro filtr „Akt v přenesené pravomoci“ a „Prováděcí akt“ |
| 4 | `annotate_acts.py` | popis z úvodního ustanovení, jinak ustanovení vyhledané modelem nebo zkontrolované přibližné shrnutí |
| 5 | `refresh_act_versions.py` | vydání a platnost verze, odkaz do e-Sbírky nebo EUR-Lexu, „Platnost od“ |
| 6 | `fetch_eurovoc.py`, `fetch_ics.py`, `extract_keywords.py`, `document_terms.py` | klíčová slova: EuroVoc u aktů EU, ICS u norem, jinak odvozená modelem |
| 7 | `text_relations.py`, `backfill_document_states.py` | vazby IMPLEMENTS a ADOPTS, vazby REPEALS a datum poslední kontroly |

- Dávka pracuje, jen když dokumentu přijatého kandidáta něco chybí: klíčová slova, nebo u právního předpisu
  text, popis či vydání verze. Pak nejdřív zálohuje databázi.
- Každý nástroj vynechá dokumenty, které už jsou úplné, a jazykový model volá jen u nového textu. Opakovaný
  běh proto nic nepokazí.
- Bez `--apply` dávka vypíše, co kterému dokumentu chybí a jaké kroky by spustila.
- Klíčová slova modelem mají strop `--budget` (výchozí 3 USD na běh). Co se do stropu nevejde, doplní další běh.
- Plánovač dávku spouští každých 5 minut pro dokumenty, které čekají na zveřejnění
  (`scheduled_harvest.sh pending`, odstavec 3), a denně pro všechny neúplné dokumenty
  (`scheduled_harvest.sh daily`). Správce ji může spustit i ručně.

## 3. Nový dokument se zveřejní až úplný

Přijetí kandidáta vytvoří dokument hned, ale s příznakem „doplňuje se“
(`Document.pending_completion`, `src/tools/publication.py`):

- Návštěvník ho nevidí: veřejný katalog, vyhledávání, počty, exporty, vazby z jiných dokumentů ani stránky
  dokumentu a jeho textu ho neukážou (stránka vrátí 404).
- Přihlášený editor ho vidí; stránka dokumentu nese upozornění, že se dokument doplňuje.
- Dávka spuštěná s `--pending` doplní jen dokumenty s příznakem (verze a vazby omezí na ně) a po
  doběhnutí všech kroků je zveřejní. Co se doplnit nepodařilo, nese jako dosud příznak „Ke kontrole“ a
  dořeší ho editor; zveřejnění to nezdrží.
- Plánovač tuto dávku spouští každých 5 minut (`h2db-pending.timer` nebo řádek crontabu). Když nic
  nečeká, skončí hned a nic nezapíše; když drží zámek jiný běh, počká na další krok. Nový dokument je
  tak veřejný zhruba za 5 až 15 minut po potvrzení přijetí.
- Web dávku nespouští sám: běží pod uživatelem `www-data`, který nesmí zapisovat stažené texty, zálohy
  ani číst klíč k jazykovému modelu.
- Sloupec přidá dávka nebo `publication.py --apply`. Bez něj aplikace i přijetí kandidáta fungují jako
  dříve.

## 4. Vazby z textu dokumentu

`src/tools/text_relations.py` přidává vazby, které dokument uvádí sám:

- **IMPLEMENTS:** český předpis uvádí transponované akty EU v poznámce pod čarou k větě „Tento zákon
  zapracovává příslušné předpisy Evropské unie<n>)“. Každý řádek poznámky začíná jedním aktem. Akty
  uvedené dál v řádku („ve znění směrnice …“) jsou jeho novely a nebereme je. Poznámka „1a)“ je samostatná:
  v energetickém zákoně vyjmenovává přímo použitelná nařízení, nikoli transponované směrnice. Vazbu
  vytvoříme jen k aktu EU, který databáze má, a to k jeho českému znění.
- **ADOPTS:** národní norma přejímá mezinárodní nebo evropskou normu se stejným základním označením
  („ČSN EN ISO 11114-4“ přejímá „ISO 11114-4“).

Všechny nalezené vazby nástroj zapíše do stavového souboru `data/document_relations_text.json`, aby je
obnovila i přestavba databáze, a do databáze vloží ty, které v ní chybějí. Nic nemaže. Nad databází
k 28.11.2026 našel 81 vazeb IMPLEMENTS a 141 vazeb ADOPTS, z nich 36 v databázi chybělo.

## 5. Opravy popisu z úvodního ustanovení

Na nově přijatých předpisech se ukázaly dvě chyby vzoru (`act_provisions.py`), které jsme opravili:

- **Oznamovací věta:** § 1 vyhlášky č. 345/2002 Sb. („Tato vyhláška byla oznámena v souladu se směrnicí
  … 98/34/ES“) nepopisuje předmět úpravy. Vzor ho odmítne a ustanovení vyhledá model.
- **Nadpis části:** § 1 zákona č. 586/1992 Sb. stojí před první částí zákona a popis končil jejím nadpisem
  („ČÁST PRVNÍ DAŇ Z PŘÍJMŮ FYZICKÝCH OSOB“). Ustanovení nyní končí i před nadpisem první části či hlavy.

Úprava změnila popis jen u tří předpisů z 778 textů: u dvou uvedených a u zákona č. 133/1985 Sb., který
měl stejnou chybu jako zákon č. 586/1992 Sb.

## 6. Co zbývá

- Předvyplnit popis a shrnutí už u kandidáta ve frontě, aby je editor viděl při rozhodování. U zhruba
  600 kandidátů by to stálo výrazně víc modelových volání; necháváme to v issue #49 jako další krok.
- Vazby AMENDS a REPEALS u nového předpisu vznikají jen z podkladů kandidáta a z kontroly platnosti.
  Novely, které předpis neuvádí v poznámce, zachytí až editor.

## 7. Příkazy

```
.venv/bin/python src/tools/complete_documents.py                  # co chybí, nanečisto
.venv/bin/python src/tools/complete_documents.py --apply          # záloha a doplnění
.venv/bin/python src/tools/complete_documents.py --pending --apply  # jen dokumenty čekající na zveřejnění
.venv/bin/python src/tools/publication.py --apply                 # sloupec Document.pending_completion
.venv/bin/python src/tools/text_relations.py                      # vazby z textu, nanečisto
```
