# Adresář /deploy/scheduler

Návrh plánovače sběru sledovaných zdrojů (`doc/DATA_SOURCES.md`, odstavec 8.17;
četnosti podle `doc/DATABASE_SCOPE.md`, odstavec 6). **Nic z toho není
nainstalováno**: zda a kde plánovač poběží, rozhoduje zadavatel (požadavek R1.9,
`doc/DATA_SOURCES.md`, odstavec 4.5).

Všechny varianty volají týž skript `src/tools/scheduled_harvest.sh <četnost>`
(záloha databáze, běh zdrojů dané četnosti s `--apply`, stavy dokumentů a data
poslední kontroly). Ručně jej lze spustit i nanečisto (`--dry-run`).

* `h2db-harvest@.service` — služba systemd pro jeden běh; instance je četnost
  (`weekly`, `monthly`, `quarterly`, `states`), běží pod uživatelem `laborator`
  v hlavním stromu `/home/laborator/DEVEL/nahyc-h2db`.
* `h2db-harvest-weekly.timer` — v pondělí 3:30: registry předpisů a návrhů.
* `h2db-harvest-monthly.timer` — 2. den v měsíci 4:30: normy, kanály a stránky
  orgánů, stav ČSN/STN, kontrola dostupnosti zdrojů.
* `h2db-harvest-quarterly.timer` — 3. ledna, dubna, července a října 5:30:
  technická pravidla, metodiky, odborné publikace.
* `h2db-states-monthly.timer` — 1. den v měsíci 0:30: jen stavy dokumentů
  (`scheduled_harvest.sh states`, tj. záloha a `backfill_document_states.py`).
  ČSN nabývají účinnosti prvním dnem měsíce; nové vydání normy, jež kontrola
  katalogu ČSN zachytila jako vydané s pozdější účinností, se v ten den stane
  aktuální verzí dokumentu (`src/tools/norm_editions.py`; ČSN EN 13445 z 12/2026
  k 01.01.2027).
  Po stavech v týž běh i konsolidovaná znění aktů EU (jako `daily`).
* `h2db-consolidations-daily.timer` — denně 1:15: konsolidovaná znění aktů EU
  ze seznamu `data/eu_consolidated_acts.json` (CLP, REACH;
  `scheduled_harvest.sh daily`, tj. `refresh_eu_consolidations.py --apply --backup`):
  nové znění zjištěné v Cellaru se v den své účinnosti stane aktuální verzí
  dokumentu, jeho text se stáhne z Cellaru a vyčistí (`doc/CELLAR_FULLTEXT.md`,
  odstavec 7). Záloha databáze jen před změnou. Nové konsolidované znění CLP
  nabývá účinnosti 01.01.2027. Potom verze ostatních českých předpisů a aktů EU
  (`refresh_act_versions.py --apply --backup`, issue #38, `doc/VERZE_PREDPISU.md`):
  nové znění v e-Sbírce nebo Cellaru se stane verzí dokumentu a v den účinnosti
  aktuální, jeho text se stáhne a vyčistí.
* `h2db-pending.timer` — každých 5 minut: dokumenty kandidátů přijatých od
  posledního běhu doplní o text, popis, verze, klíčová slova a vazby a zveřejní je
  (`scheduled_harvest.sh pending`, tj. `complete_documents.py --pending --apply`, issue #49,
  `doc/DOPLNENI_DOKUMENTU.md`). Do té doby vidí nový dokument jen přihlášení editoři.
  Když nic nečeká, běh skončí hned a nic nezapíše; když drží zámek jiný běh, počká
  na další pětiminutový krok. Denní běh (`daily`) doplňuje i ostatní neúplné dokumenty.
* `h2db-harvest.crontab` — tytéž běhy jako řádky crontabu (varianta bez systemd).

**Plánovač běží od 28.11.2026 v uživatelském cronu správce** na serveru provozní
verze (vm-nahyc.fel.zcu.cz, adresář `/home/prikryl/DEVEL/nahyc-h2db`), s řádky
z `h2db-harvest.crontab`. Časovače systemd zůstávají jen jako návrh. Na testovací
verzi plánovač neběží: její databázi nahrazuje jednou týdně kopie provozní
databáze. Kdyby běh 1. den v měsíci neproběhl, provede správce v hlavním stromu
provozní verze ruční běh (`doc/PROVOZ.md`, odstavec 5.4):

    .venv/bin/python src/tools/backup_db.py --reason before_states_manual
    .venv/bin/python src/tools/backfill_document_states.py --apply
    .venv/bin/python src/tools/refresh_eu_consolidations.py --apply

Instalace časovačů systemd (varianta, dosud nepoužitá):

    sudo cp deploy/scheduler/h2db-harvest@.service deploy/scheduler/h2db-harvest-*.timer deploy/scheduler/h2db-states-monthly.timer deploy/scheduler/h2db-consolidations-daily.timer deploy/scheduler/h2db-pending.timer /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now h2db-harvest-weekly.timer h2db-harvest-monthly.timer h2db-harvest-quarterly.timer h2db-states-monthly.timer h2db-consolidations-daily.timer h2db-pending.timer
    systemctl list-timers 'h2db-*'

nebo, jako na provozní verzi, `crontab -e` uživatele, který aplikaci udržuje,
a vložit řádky z `h2db-harvest.crontab`.
