# Zdroje dat a registr sledovaných zdrojů

> Historie dokumentu:  
> 2026-10-28 jprk Převzato z odstavce 11 dokumentu `doc/AUTOMATION.md` (větev `automation`, stav 2026-10-24)  
> 2026-10-28 jprk Doplněno z návrhu katalogu informačních zdrojů: role a priority zdrojů, 36 nových zdrojů ověřených živě, pořadí prací, zpracování nálezu, vyhledávací výrazy, výhled  
> 2026-10-28 jprk Plán vytěžování zdrojů (odstavec 4) a pole `signal` a `stage` v registru  
> 2026-10-29 jprk Etapa E0 provedena (odstavec 4.3), první kontrola dostupnosti  
> 2026-11-04 jprk Provoz vytěžování a výsledky etapy E0 (odstavec 8)  
> 2026-11-04 jprk Etapa E1 provedena (odstavce 4.3 a 8.7)
> 2026-11-04 jprk Rozbor nálezů e-Sbírky a návrh řešení šumu (odstavec 8.8)
> 2026-11-04 jprk Omezení šumu provedeno (odstavec 8.9)
> 2026-11-04 jprk Etapa E2 provedena (odstavce 4.3 a 8.10)
> 2026-11-04 jprk Souhrn stavu a postup prvního ostrého běhu (odstavec 8.11)
> 2026-11-05 jprk Etapa E3 provedena (odstavce 4.3, 8.11 a 8.12)
> 2026-11-05 jprk Etapa E4 provedena (odstavce 4.3, 8.11 a 8.13)
> 2026-11-05 jprk Etapa E5 provedena (odstavce 4.3, 8.11 a 8.14); TRIS převeden na zakázaný zdroj
> 2026-11-05 jprk Etapa E6 provedena, plán vytěžování dokončen (odstavce 2, 4.3, 8.11 a 8.15)
> 2026-11-05 jprk Zkouška prvního ostrého běhu na vývojové instalaci a prohlížečový test řetězu (odstavec 8.16)
> 2026-11-19 jprk Postup prvního ostrého běhu nad živou databází, návrh plánovače, datum poslední kontroly a převod návrhu na vyhlášený předpis (odstavec 8.17)
> 2026-12-09 jprk Kapitola 0: původ dat databáze — výchozí rešerše, doplňující importy, referenční sada MPO, ověřovací zdroje

Tento dokument popisuje zdroje dat databáze: v kapitole 0 to, odkud pochází
její dnešní obsah, v odstavcích 1 až 8 registr zdrojů, v nichž opakovaně hledáme nové
regulační dokumenty pro databázi regulačních předpisů a předrealizačních
procesů (výsledek V01 dílčího projektu DP004). Registr sám je uložen
v souboru `data/monitored_sources.json`. Které dokumenty má databáze
obsahovat a jak často se obsah kontroluje, vymezuje `doc/DATABASE_SCOPE.md`;
řetězec, jímž se nalezený dokument dostává do databáze, popisuje
`doc/AUTOMATION.md` (zatím jen na vývojové větvi `automation`).

Předmětem registru jsou **zdroje, nikoli soupis jednotlivých předpisů**.
Že je zdroj pro vodíkové technologie tematicky relevantní, neznamená, že se na
každou vodíkovou instalaci vztahují všechny dokumenty, které zdroj nabízí.

---

## 0. Původ dat databáze

Tato kapitola popisuje, odkud pochází dnešní obsah databáze: tři výchozí
rešerše, z nichž databáze vznikla, doplňující importy, jimiž jsme mezery
v rešerších postupně zaplňovali, referenční sadu Ministerstva průmyslu
a obchodu a zdroje, z nichž údaje o dokumentech ověřujeme a doplňujeme.
Průběžnému vyhledávání nových dokumentů jsou věnovány odstavce 1 až 8.

Kapitolu číslujeme nulou, aby se nezměnila čísla odstavců 1 až 8, na něž
odkazují další dokumenty i zdrojový kód. Počty dokumentů odpovídají stavu
živé databáze `h2regdocs` k 09.12.2026 (1516 dokumentů). Zdroj, z něhož
dokument pochází, uvádí sloupec `Document.zdroj_dat`; dokument sloučený
z několika zdrojů nese všechny jejich názvy oddělené čárkou.

### 0.1 Tři výchozí rešerše

Obsah databáze vychází ze tří rešerší, zpracovaných v roce 2025 a pojmenovaných
podle autorů. Rešerše se liší zaměřením i formou; každá je uložena ve vlastním
adresáři `data/` spolu s původními soubory a postupem zpracování
(`0README.md` daného adresáře).

| Rešerše | Adresář | Původní podklad | Zaměření | Záznamů | Dokumentů v databázi |
|---|---|---|---|---|---|
| Prokop | `data/20250303_Prokop/` | dokument Word `Normy vodik LD.docx` | technické normy (ČSN, EN, ISO) | 54 | 36 (a 9 sloučených s jinými zdroji) |
| Sinay — předpisy | `data/20250712_Sinay/` | tabulky přehledu slovenské legislativy (2024) | slovenské předpisy a jejich české a unijní protějšky | 48 řádků, 79 záznamů | 47 (a 9 sloučených) |
| Sinay — normy | `data/20250712_Sinay/` | seznam norem (PDF, 11.02.2025) a německá vodíková cestovní mapa s přiřazením STN (2024) | slovenské, německé, mezinárodní a další normy | 1942 | 1017 (a 6 sloučených) |
| Haltuf | `data/20250915_Haltuf/` | tabulka `Databáze dokumentů H2.xlsx` (10.07.2025) | předpisy EU a ČR podle oblastí řetězce vodíku | 179 | 66 (a 15 sloučených) |

**Rešerše Prokop** (`zdroj_dat` = `Prokop_Normy`) je soupis 54 technických
norem rozdělených do tematických sekcí — materiály pro vodíkové technologie,
bezpečnost a řízení rizik, palivové články, zkoušení materiálů, plnicí stanice,
kvalita vodíku a další. U každé normy uvádí označení, název, kategorii, platnost,
anotaci, klíčová slova a odkaz. Z dokumentu Word se převádí skripty
`read_docx.py` a `parse_norms.py` do souboru `normy_vodik.json`.

**Rešerše Sinay** má dvě samostatné části:

* **Předpisy** (`Sinay_Zakony`) vycházejí z tabulek přehledu závazné slovenské
  legislativy pro vodík (`raw/H2_Prehlad_zavaznej_legislativy_VERZIA-2024_07_09.xlsx`
  a `raw/H2_prehlad_legislatívy ŠT-18.9.2024.xlsx`), z nichž vznikla vyčištěná
  tabulka `20250927_sinay_zakony.xlsx` se 48 řádky. Každý řádek uvádí slovenský
  předpis, případně jeho český a unijní protějšek s odkazy a českým gestorem.
  Česká a unijní pole byla doplněna jazykovým modelem (skript `process_laws.py`);
  jde proto o podklad, který bylo nutné ověřovat proti autoritativním zdrojům
  (odstavec 0.4). Od 15.09.2026 se každý řádek štěpí na samostatné dokumenty
  podle jurisdikce (slovenský, český a unijní), propojené vazbami
  `NATIONAL_EQUIVALENT` a `IMPLEMENTS` (`doc/PLAN.md`, odstavec 15).
* **Normy** (`Sinay_Normy`) jsou největší částí korpusu: skript
  `parse_sinay_norms.py` je sestavuje ze statického seznamu norem ve formátu PDF
  (`raw/Zoznam_noriem_vodik-11_02_2025.pdf`) a z tabulky německé vodíkové
  cestovní mapy s návrhem přiřazení slovenských norem
  (`raw/Zoznam_noriem_Vodik_Road_map_Nemecko_Priradenie_STN_VERZIA_2024_06_27b.xlsx`).
  Z 1942 záznamů je 761 slovenských, 428 německých, 310 mezinárodních, 148
  amerických, 84 evropských a u 200 jurisdikci nelze určit. Zahraniční norma
  zůstává samostatným dokumentem i tehdy, když má české převzetí; shodu s ČSN
  vykazuje jen samostatná zpráva `sinay_normy_csn_equivalents.json`.

**Rešerše Haltuf** (`Haltuf_Dokumenty`) je tabulka předpisů rozdělená podle
oblastí řetězce vodíku: výroba (A), distribuce (B), skladování (C), obecné
využití (D) a využití v železniční dopravě. U dokumentu uvádí název, odkaz,
odpovědný resort, orgán a generální ředitelství Evropské komise, platnost,
ratifikaci, jazykovou verzi a poznámku. Kvůli složité struktuře původní tabulky
se data převádějí přes dílčí soubory CSV (`extract_tables.py`, `process_haltuf.py`)
do souboru `haltuf_combined.json`. Akty EU vede tabulka zpravidla dvakrát, v české
a v anglické jazykové verzi; tyto dvojice jsou od 26.10.2026 samostatnými
dokumenty propojenými vazbou `TRANSLATION_OF` (`doc/PLAN.md`, odstavec 47).

Rešerše se vzájemně překrývají; shodné dokumenty slučuje skript
`deduplicate_db.py`. Žádná z rešerší netvrdí, že je úplná, a jejich úplnost
měříme samostatně (`doc/DATABASE_SCOPE.md`, odstavec 7, a `doc/CITATION_CLOSURE.md`).

### 0.2 Doplňující importy

Mezery v rešerších jsme zaplňovali menšími, cíleně ověřenými soubory. Každý je
již ve tvaru záznamu, který čte `build_unified_db.py`, a každý dokument v něm
byl před zařazením ověřen proti autoritativnímu zdroji, nikoli odhadnut.

| `zdroj_dat` | Soubor v `data/` | Obsah a způsob ověření | Dokumentů |
|---|---|---|---|
| `V02_Bibliografie` | `v02_bibliography_documents.json` | předpisy a normy citované v dokumentu V02 (procesní uzly U2–U7 a bibliografie), které v korpusu chyběly | 12 |
| `EU_Transposition_Targets` | `eu_transposition_targets.json` | akty EU, které transponují české předpisy z rešerší; ověřeny ručně na EUR-Lexu | 3 (a 3 sloučené) |
| `EU_Transposition_Targets_Import` | `discovered_eu_transposition_targets.json` | akty EU uvedené v poznámkách a přílohách českých předpisů jako transponované; ověřeny v Cellaru (`populate_eu_transposition.py`) | 64 |
| `EU_Hydrogen_Discovery` | `discovered_eu_hydrogen_acts.json` | závazné akty EU nalezené vyhledáváním v Cellaru a znovu ověřené před zápisem (`add_eurlex_hydrogen_acts.py`) | 13 |
| `CZ_Hydrogen_Discovery` | `discovered_cz_hydrogen_acts.json` | české předpisy nalezené fulltextovým vyhledáváním v otevřených datech e-Sbírky a ověřené na zakonyprolidi.cz (`add_esbirka_hydrogen_acts.py`) | 2 |
| `MPO_Hydrogen_Strategy` | `mpo_hydrogen_strategy_documents.json` | Vodíková strategie ČR (2021) a její aktualizace (2024), ověřeny ručně | 2 |
| `Strategy_Research` | `strategy_documents.json` | národní a unijní strategie priority A a B, doplněné podle připomínky 9 MPO (`doc/MPO_PRIPOMINKY.md`) | 20 |
| `HYTEP` | `discovered_hytep_hydrogen_docs.json` | dokumenty z kurátorovaných stránek České vodíkové technologické platformy (`add_hytep_hydrogen_docs.py`) | 18 |
| `ISO_Catalog` | `discovered_iso_parent_standards.json` | mezinárodní normy ISO, z nichž vycházejí národní převzetí v korpusu, ověřené na iso.org (`add_missing_iso_parents.py`) | 104 |
| `CSN_Adoption_AgenturaCAS` | (vzniká při sestavení) | česká převzetí mezinárodních norem potvrzená v katalogu ČSN online, jež v korpusu neměla vlastní záznam | 7 |
| `Kandidáti` | `accepted_candidates.json` | kandidáti přijatí dvěma editory na stránkách `/admin/candidates` (odstavec 5 a `doc/PLAN.md`, odstavec 48) | 84 |

### 0.3 Referenční sada Ministerstva průmyslu a obchodu

Ministerstvo průmyslu a obchodu zaslalo 22.05.2026 jako přílohu připomínek
k výsledku V01 dvě tabulky předpisů datované 30.04.2026 (`data/20260430_MPO/`,
`doc/MPO_PRIPOMINKY.md` a `doc/MPO_TABULKY.md`). Tabulky nejsou importem:
slouží jako první **zlatá sada**, tedy nezávislý seznam dokumentů, které do
databáze patří, a proti ní měříme pokrytí (`mpo_coverage.json`). Řádky, které
databáze neobsahovala, jsou vedeny jako kandidáti ze zdroje „MPO/CDV 30. 4. 2026“
(`mpo_candidates.json`).

### 0.4 Zdroje pro ověření a doplnění údajů

Následující zdroje do databáze nové dokumenty přímo nepřinášejí; ověřujeme v nich
údaje o dokumentech, které už v databázi jsou, a stahujeme jejich plné texty.

* **EUR-Lex a Cellar** (`eur-lex.europa.eu`, SPARQL `publications.europa.eu`) —
  české názvy aktů EU, odpovědné generální ředitelství Evropské komise (gestor),
  platnost a akty, které daný akt zrušily, a plné texty v jazyce dokumentu.
* **e-Sbírka** (otevřená data, SPARQL `opendata.eselpoint.gov.cz`) — ověření
  citace českého předpisu a jeho účinnosti; oficiální odkaz na `e-sbirka.gov.cz`.
* **Zákony pro lidi** (`zakonyprolidi.cz`) — názvy a plné texty českých předpisů
  a údaj o předpisu, který předpis zrušil (v otevřených datech e-Sbírky chybí).
* **Slov-Lex** (`slov-lex.sk`) — plné texty slovenských předpisů.
* **ČSN online** (`csnonline.agentura-cas.cz`) — názvy, platnost a česká převzetí
  norem; **normoff.gov.sk** — předmět slovenských norem; **iso.org**, **iec.ch**,
  **DVGW** a **EIGA** — metadata mezinárodních, německých a průmyslových norem
  a publikací. Plné texty norem databáze neposkytuje (`doc/REQUIREMENTS.md`, R4.1).
* **UNECE, OTIF a Ministerstvo dopravy** — texty mezinárodních smluv ADR a RID.
* **Česká vodíková technologická platforma (HYTEP)** a **Ministerstvo průmyslu
  a obchodu** — plné texty strategií, studií a metodik.

Výsledky těchto ověření se ukládají do mezipamětí v `data/` (například
`site_metadata_cache.json`, `eu_gestor_cache.json`, `validity_cache.json`
a `fulltext_manifest.json`), aby se při přestavbě databáze nemusely opakovat.

### 0.5 Souhrn

| Původ | Dokumentů |
|---|---|
| Tři výchozí rešerše (včetně dokumentů sloučených s jinými zdroji) | 1187 |
| Doplňující importy | 245 |
| Přijatí kandidáti | 84 |
| **Celkem** | **1516** |

Nové dokumenty dnes přicházejí jen dvěma cestami: z průběžného vytěžování
zdrojů podle tohoto registru (odstavce 4 a 8) a z ručních návrhů editorů; obě
procházejí frontou kandidátů a přijetím dvěma editory.

---

## 1. Účel registru

Dnešní sledování stojí na třech zdrojích se screeningovými skripty
`src/tools/screen_eurlex.py`, `screen_esbirka.py` a `screen_slovlex.py`
(`doc/AUTOMATION.md`, odstavec 4.1), což zdaleka nepokrývá místa, kde nové
vodíkové předpisy vznikají. Registr `data/monitored_sources.json` proto vede
**úplný seznam zdrojů, jež sledujeme nebo sledovat chceme** — 78 položek,
u každé ověřená adresa, způsob dotazování, přínos a překážky. Registr je
strojově čitelný, aby z něj mohly budoucí screeningové skripty vycházet,
a zároveň čitelný člověkem, protože rozhodnutí typu „tento zdroj sledovat
nebudeme“ je nutné uchovat i s odůvodněním.

Registr je pracovní verzí: sám nic nestahuje ani nezapisuje do korpusu
a žádný skript z něj zatím nečte.

## 2. Struktura záznamu

Každá položka nese pole `id`, `name`, `category`, `jurisdiction`, `url`,
`access` (způsob a případná strojově čitelná adresa), `status`,
`screener` (cesta ke skriptu, pokud existuje), `cadence` (navrhovaná
perioda), `priority`, `role`, `signal` a `stage` (druh signálu a etapa
zapojení podle plánu vytěžování, odstavec 4), `adds` (co zdroj přináší nad
rámec stávajícího pokrytí), `constraints` a `verified_at`.

Pole `status` nabývá sedmi hodnot:

| Hodnota | Význam | Počet |
|---|---|---|
| `automated` | Sledujeme dnes, existuje skript. | 39 |
| `ready` | Strojově čitelná cesta ověřena, zbývá ji zapojit. | 6 |
| `needs_work` | Dostupné, ale vyžaduje sběr z HTML nebo nestabilní vzor adresy. | 8 |
| `manual_only` | Vhodné jen k občasné lidské kontrole, ne k automatizaci. | 16 |
| `prohibited` | Podmínky užití nebo `robots.txt` automatizovaný přístup zapovídají. | 6 |
| `blocked` | Technická překážka (ochrana proti robotům, aplikace vykreslovaná až v prohlížeči, rozhraní dostupné jen po registraci). | 2 |
| `rejected` | Ověřeno a zavrženo pro nedostatek užitečného signálu. | 1 |

Počty odpovídají stavu po etapě E6 (05.11.2026). Stav `automated` mají zdroje,
jež čte spouštěč (pole `screener` uvádí adaptéry), a pět zdrojů se starším
vlastním skriptem, jež spouštěč záměrně nevolá (odstavec 8.7). Stavy `ready`
a `needs_work` mají zdroje sloužící k dohledání na vyžádání a podklady
(`context`), jež se pravidelně neprocházejí.

Pole `verified_at` nese datum, kdy byla adresa naposledy ověřena živě.
Den, kdy ji ověřila kontrola dostupnosti, se od 29.11.2026 zapisuje do
stavového souboru `data/source_verification.json`, ne do registru, který je
konfigurací v Gitu. V registru zůstává datum zapsané v Gitu (při přidání
nebo opravě zdroje, případně z dřívějších kontrol); nástroje pracují
s pozdějším z obou dat (`source_registry.py`).
Hodnota `null` znamená, že zdroj je v aktivním používání pipeline, a jeho
dostupnost tedy ověřuje provoz sám; u nově navržených zdrojů je datum
vyplněno vždy. Jedinou výjimkou je adresa kanálu RSS u ERÚ, převzatá
z patičky ověřené stránky, ale samostatně neověřená — v poli
`constraints` je to uvedeno.

Pole `access.method` udává způsob získávání dat: `sparql`, `rest_api`,
`json_api`, `rss`, `bulk_download` (hromadné stažení úplné datové sady,
například otevřených dat Poslanecké sněmovny), `pdf_pattern`, `pdf_index`,
`html`, `headless_browser` a `none`. Adresu v `access.endpoint` uvádíme jen
tehdy, byla-li ověřena dotazem; to, že zdroj rozhraní inzeruje, nepostačuje.

### 2.1 Role zdroje

Pole `role` zachycuje, jakou úlohu zdroj pro databázi plní. Jeden zdroj může
plnit více rolí:

- **P** — Primární právní zdroj: oficiální vyhlašování nebo autoritativní
  evidence právních aktů a jejich znění.
- **L** — Legislativní proces: návrhy, připomínky, jednání, pozměňovací
  návrhy a připravované změny.
- **N** — Normativní a technický zdroj: technické normy, technická pravidla
  a jejich katalogy.
- **M** — Metodický a regulační zdroj: výklady, postupy, metodiky
  a informace příslušných orgánů.
- **E** — Evidence záměrů a subjektů: posuzování záměrů, oznámené
  a akreditované subjekty a příklady uplatnění předpisů.
- **S** — Sekundární odborný zdroj: studie, doporučení, bezpečnostní
  návody, tematické rozcestníky a odborný tisk.

Role popisuje zdroj, nikoli jednotlivý dokument. Právní závaznost dokumentu
posuzujeme samostatně a neodvozujeme ji z toho, kdo web provozuje
(`doc/DATABASE_SCOPE.md`, odstavec 4).

### 2.2 Priorita zdroje

Pole `priority` nabývá hodnot `A`, `B` a `C` (u zavržených a zakázaných zdrojů
`null`). **Priorita zdroje nesouvisí s úrovněmi pokrytí A, B a C** podle
`doc/DATABASE_SCOPE.md`, odstavec 2; jde o shodné označení dvou nezávislých
stupnic.

| Priorita | Význam | Režim | Počet |
|---|---|---|---|
| A — nezbytný | Bez zdroje by bylo regulační pokrytí výrazně neúplné. | První vlna, průběžné sledování. | 16 |
| B — vysoká | Zdroj významně rozšiřuje věcné pokrytí nebo umožňuje ověřovat údaje. | Druhá vlna, pravidelná kontrola. | 30 |
| C — doplňková | Především metodický, srovnávací či úzce specializovaný přínos. | Rešerše podle věcné potřeby. | 28 |

### 2.3 Kategorie a jurisdikce

Pole `category` třídí zdroje podle druhu provozovatele: `legal_register`
(sbírky a registry předpisů), `draft_legislation` (registry návrhů a průběhu
legislativního procesu), `standards_body` (normalizační orgány a katalogy
norem a technických pravidel), `treaty_body` (orgány mezinárodních smluv),
`ministry`, `regulator` (energetičtí regulátoři), `authority` (jiné orgány
státní správy, inspekce a agentury), `case_register` (evidence záměrů,
oznámených a akreditovaných subjektů), `industry_association`,
`policy_tracker`, `metadata_catalogue` a `press_social`.

Pole `jurisdiction` nabývá hodnot `CZ`, `SK`, `EU`, `DE` a `international`.
Zahraniční předpisy (`DE`) slouží jen ke srovnání a k výkladu zahraničních
metodik, nikoli jako zdroj povinností podle českého práva.

## 3. Co registr přináší nového

Nejcennější zjištění se týká **včasného signálu**. Dnes vidíme předpis
až po vyhlášení; tři ověřené zdroje jej ukazují dříve:

1. **VeKLEP (ODok)** — Návrhy českých zákonů, nařízení vlády a vyhlášek
   v legislativním procesu, včetně připomínkového řízení. Nabízí
   stránkované rozhraní JSON (ověřeno: 8 655 položek) i kanál RSS.
   Patrně nejvýznamnější jednotlivý nález.
2. **Slov-Lex — legislatívny proces** — Slovenské návrhy v pripomienkovém
   konaní, a to prostým kanálem RSS. Obchází tím potíž, kvůli níž dnes
   Slov-Lex sledovat neumíme: vyhledávací rozhraní je aplikace
   vykreslovaná až v prohlížeči, kdežto tento kanál je běžné HTTP.
3. **Věstník ÚNMZ** — Měsíční přehled vydaných a zrušených ČSN
   v předvídatelně pojmenovaném souboru PDF. Nahradil by dnešní
   dotazování po jednotlivých označeních jedním hromadným přírůstkem.

Nejhodnotnějším dosud nedostupným zdrojem zůstává **rejstřík projednávání
ve výborech**, jenž nese návrhy prováděcích aktů před vyhlášením. Katalog
`data.europa.eu` sice inzeruje distribuci ve formátu CSV, ověřením se
však ukázalo, že uvedená adresa vrací tentýž obal aplikace jako rejstřík
sám. Získání dat by vyžadovalo headless prohlížeč — stejný postup, jaký
si už vyžádaly weby `iso.org` a `iec.ch`.

Pro oblast norem platí stejné omezení jako u stahování plných textů
(`doc/AUTOMATION.md`, odstavec 4.2): sledujeme výhradně katalogová
a bibliografická data, nikdy chráněné plné texty. U dvou jinak velmi
relevantních zdrojů (ISO/TC 197 a CEN/CLC/JTC 6 *Hydrogen in energy
systems*) jde nad rámec technické překážky i o výslovný zákaz —
`robots.txt` výboru CEN/CENELEC zapovídá veškerý automatizovaný přístup,
ačkoli by jeho stránky byly technicky snadno čitelné. Takový zdroj proto
vedeme jako `prohibited` a nesledujeme jej; náhradní cestou je katalog
ČSN, jenž převzaté evropské normy zrcadlí.

Samostatnou kapitolou je odborný tisk a sociální sítě. Prověřili jsme
šest kanálů a **pět z nich zavrhli**: dva zapovídají automatizovaný
přístup v podmínkách užití (u jednoho jde o formální výhradu podle
§ 44b německého autorského zákona), jeden je placený a jeden sice nabízí
bezvadný kanál RSS, avšak bez jakéhokoli regulačního obsahu. Zbylé dva
vedeme jako `manual_only`. Důvod je zásadní a platí pro celou kategorii:
zpráva v tisku ani příspěvek na sociální síti nemohou být pramenem
záznamu v této databázi — jsou nanejvýš upozorněním, jež je stejně nutné
ověřit v autoritativním registru, který již sledujeme. Ze sociálních sítí
je ostatně automatizovanému čtení otevřena jediná (Bluesky); X i LinkedIn
jsou bez placeného přístupu uzavřené. Obdobně platí pro všechny sekundární
zdroje (role S): odborný komentář, metodika nebo prezentace nemusí odrážet
nejnovější právní stav a nemají účinky právního předpisu.

### 3.1 Doplnění podle návrhu katalogu (28.10.2026)

Návrh katalogu informačních zdrojů uváděl 55 zdrojů v sedmi oblastech.
Osmnáct z nich registr již obsahoval; zbylých 37 jsme doplnili jako 36 nových
položek (dvě publikační místa European Hydrogen Safety Panel vedeme jako jeden
zdroj) a každou ověřili živě (stav HTTP, `robots.txt`, kanály RSS a rozhraní,
u kanálů počet a datum položek). Dvě z nových položek doplňují stávající zdroj
téhož provozovatele o jinou stránku (DG ENER — trh s vodíkem, CEN/CENELEC —
přehled pro vodík). U devíti stávajících položek ověření přineslo upřesnění
(`esbirka-lod`, `csn-online`, `unece-wp29`, `iec-catalogue`, `sae-standards`,
`eiga-publications`, `cen-clc-jtc6`, `clean-hydrogen-partnership`,
`dg-ener-hydrogen`). Z nových zdrojů je 13 ve stavu `ready`, 11 `needs_work`,
6 `blocked` a 6 `manual_only`.

Doplněné zdroje podle oblastí:

- **Česká legislativa a legislativní proces** — e-Legislativa, sněmovní
  a senátní tisky, Sbírka právních předpisů územních samosprávných celků.
- **Legislativní proces EU** — Legislative Observatory Evropského parlamentu,
  veřejný registr dokumentů Rady EU, TRIS, registr dokumentů Komise.
- **Normy** — souhrnné seznamy harmonizovaných norem Evropské komise,
  přehled CEN/CENELEC pro vodík, katalog technických pravidel TPG Českého
  plynárenského svazu.
- **České orgány** — MMR (stavební právo), MŽP, Technická inspekce ČR,
  Hasičský záchranný sbor ČR, Státní úřad inspekce práce, CENIA
  (integrovaná prevence), informační systém EIA, Česká inspekce životního
  prostředí, Český metrologický institut, Česká obchodní inspekce, Český
  institut pro akreditaci.
- **Orgány EU** — DG ENER (trh s vodíkem), referenční dokumenty BREF,
  ECHA CHEM, NANDO, Agentura EU pro železnice, European Hydrogen Safety Panel.
- **Doprava** — Ministerstvo dopravy (ADR, drážní oblast), Drážní úřad (RID),
  EHK OSN (nebezpečné věci včetně ADN), OTIF (RID), IMO (IMDG).
- **Zahraniční podklady** — BAuA, Gesetze im Internet.

Ověření v několika bodech vyvrátilo nebo upřesnilo údaje návrhu:

1. **e-Sbírka a e-Legislativa** — REST API obou systémů existuje
   a dokumentace je volně dostupná, klíč však vyžaduje registraci podáním
   do datové schránky Ministerstva vnitra s posouzením předpokládaného objemu
   dotazů. Registrace je společná pro oba systémy; dokud neproběhne, vedeme
   e-Legislativu jako `blocked`. Povinné použití e-Legislativy platí pro zákony
   od 15.01.2026, pro novely zákonů je zákonem č. 583/2025 Sb. odloženo na
   15.01.2027 a rozpracované návrhy se dokončují dosavadním postupem; VeKLEP
   proto patrně bude potřeba sledovat i nadále.
2. **Senát** — `robots.txt` webu `senat.cz` zapovídá veškerý automatizovaný
   přístup, a to i ke kanálům RSS, jež Senát nabízí. Senátní tisky však
   obsahují i otevřená data Poslanecké sněmovny, jejichž stažení povoleno je;
   položka `senat-tisky` proto vede jen tuto cestu.
3. **Sbírka právních předpisů územních samosprávných celků** — není aplikací
   vykreslovanou až v prohlížeči, jak uvádělo dřívější zjištění
   (`doc/DATABASE_SCOPE.md`, odstavec 8, otázka O1), ale serverem vykreslované
   HTML s výsledky řazenými od nejnovějších. Dokumentované rozhraní ani kanál
   RSS nemá; upozornění rozesílá jen e-mailem po registraci.
4. **Ochrana proti robotům** — celá doména `unece.org` (ADR, ADN, předpisy
   pro vozidla), veřejný registr Rady EU, `baua.de` a web `echa.europa.eu` vracejí
   automatizovanému klientovi HTTP 403. Jde o technickou překážku, ne o zákaz;
   podmínky opakovaného užití dat ECHA proto zbývá přečíst ručně.
5. **Nefunkční nebo změněné adresy** — informační systém EIA leží na
   `portal.cenia.cz/eiasea/view/eia100_cr` (adresa z návrhu vrací 404),
   Legislative Observatory na `oeil.europarl.europa.eu`, referenční dokumenty
   BREF na `bureau-industrial-transformation.jrc.ec.europa.eu`, NANDO
   v aplikaci Single Market Compliance Space. Katalog ČSN zůstává na adrese
   již vedené v registru; adresa z návrhu je jen informační stránkou.
6. **Strojově čitelné cesty, které návrh neuváděl** — Legislative Observatory
   nabízí export RSS a XML (pro „hydrogen“ 139 postupů), Parlament navíc
   otevřené API; metadata norem SAE poskytuje otevřené API Crossref (98 norem
   k vodíku); Gesetze im Internet úplný seznam předpisů v XML.
7. **Změněné priority** — U pěti zdrojů jsme prioritu z návrhu snížili:
   ECHA CHEM z A na B (údaje o látkách, nikoli nové předpisy), registr
   dokumentů Komise z B na C (návrhy COM a pracovní dokumenty pokrývá
   EUR-Lex), referenční dokumenty BREF z B na C (závěry o BAT vycházejí
   v EUR-Lexu), NANDO a Český institut pro akreditaci z B na C (evidují
   subjekty, nikoli předpisy). Stávající položky ponechaly své priority,
   i když je návrh hodnotil jinak (například e-Sbírka, katalog ČSN, ISO/TC 197
   a MPO jako A).

Kanály RSS ministerstev a orgánů (MMR, MŽP, SÚIP, ČIŽP, ČOI, Drážní úřad)
nesou obecné zprávy úřadu, ne jen regulační dokumenty; stav `ready` u nich
znamená ověřený kanál, jejž bude třeba filtrovat podle vyhledávacích výrazů
z odstavce 6.

## 4. Plán vytěžování zdrojů

Tento odstavec popisuje, jak budeme ze zdrojů registru získávat dokumenty
a změny jejich stavu, a v jakém pořadí. Je zároveň zadáním pro budoucí
automatizaci: každý zdroj nese v registru pole `signal` (co z něj získáváme)
a `stage` (ve které etapě jej zapojíme), takže spouštěč popsaný v odstavci 4.2
bude moci plán číst přímo z registru.

### 4.1 Výchozí stav

Dokumenty se dnes do databáze dostávají třemi navzájem nepropojenými cestami:

1. **Screeningové skripty a skripty `add_*`** — `screen_eurlex.py`
   a `screen_esbirka.py` zapisují nálezy do
   `data/fulltext_screening_candidates.json`; skripty
   `add_eurlex_hydrogen_acts.py`, `add_esbirka_hydrogen_acts.py`
   a `add_hytep_hydrogen_docs.py` z nich po ověření a filtraci vytvářejí
   soubory `data/discovered_*.json`, jež při přestavbě načítá
   `build_unified_db.py`. Sklizeň katalogů IEC a DVGW
   (`harvest_iec_publications.py`, `harvest_dvgw_publications.py`) a modul
   `src/sites/eiga.py` fungují obdobně, každý vlastním způsobem.
2. **Fronta kandidátů** — tabulka `DocumentCandidate` a stránka
   `/admin/candidates`; plní ji uzávěr citací, kontrola platnosti (chybějící
   nástupci zrušených dokumentů) a ruční návrhy editorů. Přijetí dvěma editory
   vytvoří dokument ihned a zapíše jej do `data/accepted_candidates.json`.
3. **Agentní zpracování** (větev `automation`) — kandidáty z EUR-Lexu
   převádí na ověřené záznamy v `data/discovered_agentic_candidates.json`;
   tento soubor však přestavba zatím nenačítá (`doc/AUTOMATION.md`,
   odstavec 6.3).

Změny stavu již evidovaných dokumentů sleduje kontrola platnosti
(`check_validity.py` nad Cellarem, e-Sbírkou a zakonyprolidi.cz,
`backfill_document_states.py`) a u norem `check_csn_validity.py`
a `src/sites/normoff.py`. Žádná z cest neběží pravidelně, žádná
nezaznamenává kontroly, jež nic nepřinesly, a každý nový zdroj by dnes
znamenal další soubor `discovered_*.json` a další načítací blok
v přestavbě.

### 4.2 Cílový tvar

Navrhujeme sjednotit všechny cesty do jednoho tvaru:

```
registr zdrojů (data/monitored_sources.json: signal, stage, cadence)
      │
      │  spouštěč: harvest_sources.py --stage E2 | --cadence weekly | --source <id>
      ▼
adaptér zdroje (jeden modul na zdroj nebo na druh rozhraní, např. společný adaptér RSS)
      │  vrací nálezy jednotného tvaru
      ▼
filtr věcné příslušnosti (vyhledávací výrazy, odstavec 6; classify_candidate() pro EUR-Lex)
      │
      ├── nový dokument / návrh ──▶ fronta kandidátů DocumentCandidate (source = id zdroje)
      ├── změna stavu ───────────▶ kontrola platnosti → stavy dokumentů (DATABASE_SCOPE.md, odst. 5)
      └── každý běh ─────────────▶ záznam o kontrole (i bez nálezu)
                                        │
                                        ▼
                             editor: návrh + potvrzení druhým editorem → dokument
```

Zásady cílového tvaru:

1. **Jediná vstupní brána je fronta kandidátů.** Nový zdroj nepřidává
   soubor `discovered_*.json` ani načítací blok v přestavbě; jeho nálezy
   končí ve frontě se zdrojem uvedeným identifikátorem z registru. Klíč
   kandidáta (`CZ:N/RRRR`, `EU:RRRR/N`, označení normy) zajišťuje, že týž
   dokument nalezený více zdroji vznikne jen jednou a že zamítnutý kandidát
   se znovu neotevře; seznam zdrojů, jež dokument zachytily, je zároveň
   podkladem pro provenance (`doc/DATABASE_SCOPE.md`, odstavec 7, bod 2).
2. **Jednotný tvar nálezu.** Adaptér vrací pro každý nález: identifikátor
   zdroje, druh signálu, klíč kandidáta (je-li odvoditelný), označení,
   název, adresu, datum a doslovný doklad (úryvek ze zdroje). Nález bez
   odvoditelného klíče se do fronty dostane také, ale s příznakem k ručnímu
   doplnění, nikoli s odhadnutým klíčem.
3. **Návrhy předpisů jsou kandidáti zvláštního druhu.** Signál `draft`
   (připravovaný předpis) vede po přijetí na dokument ve stavu
   „připravovaný“ (`draft`, jenž schéma již zná); po vyhlášení jej kontrola
   platnosti převede na vyhlášený nebo účinný a propojí s vyhlášeným
   předpisem.
4. **Každý běh se zaznamená**, i když nic nepřinese: zdroj, čas, rozsah
   dotazu, počet nálezů, chyba (`doc/DATABASE_SCOPE.md`, odstavec 6).
   Prvním krokem bude soubor záznamů, později tabulka `source_check`
   (odstavec 7).
5. **Adaptér nezapisuje do databáze dokumentů.** Do databáze zapisuje jen
   přijetí kandidáta editory a kontrola platnosti; adaptéry jen čtou zdroj
   a plní frontu, takže je lze spouštět opakovaně a bez rizika.
6. **Zdroj bez adaptéru se přeskočí a ohlásí**, nikdy se nezpracuje podle
   domněnky (obdobně jako tabulka `SOURCE_HANDLING` na větvi `automation`).

Pole `signal` nabývá těchto hodnot:

| Hodnota | Co zdroj přináší | Kam nález vede | Počet zdrojů |
|---|---|---|---|
| `new_document` | Nový dokument v rozsahu databáze. | Fronta kandidátů. | 33 |
| `draft` | Návrh předpisu v legislativním procesu (včasný signál). | Fronta kandidátů, stav „připravovaný“. | 12 |
| `state_change` | Zrušení, novelizace, nabytí účinnosti, nahrazení normy u dokumentu, jejž databáze již má. | Kontrola platnosti a stavy dokumentů. | 6 |
| `lookup` | Dohledání na vyžádání pro konkrétní dokument nebo místo záměru; zdroj se pravidelně neprochází. | Editor při posuzování. | 7 |
| `context` | Rámcové a odborné podklady, upozornění; samy pramenem záznamu nejsou. | Čtvrtletní kontrolní seznam pro editora. | 16 |
| `link_check` | Jen údržba odkazů. | Hlášení nefunkčních odkazů. | 1 |

Zdroj může nést více hodnot (EUR-Lex, e-Sbírka a Věstník ÚNMZ přinášejí
nové dokumenty i změny stavu). Zakázané a zavržené zdroje mají seznam prázdný.

### 4.3 Etapy

Etapy jsou seřazeny sestupně podle poměru přínosu k pracnosti; v rámci etapy
postupujeme podle priority zdroje. Každá etapa končí testy adaptérů nad
uloženými ukázkovými odpověďmi zdrojů (bez síťového přístupu) a zkušebním
během proti `h2regdocs_test`.

**E0 — Základ (bez nových zdrojů).** Spouštěč `harvest_sources.py`, jenž čte
registr a podle pole `stage`, `cadence` nebo identifikátoru volá adaptéry;
jednotný tvar nálezu; zápis do fronty kandidátů s identifikátorem zdroje
a s druhem `draft`; záznam o každém běhu; **kontrola dostupnosti** všech
78 adres registru (`url`, `access.endpoint`), jež hlásí změněné a nefunkční
adresy a aktualizuje `verified_at`. Kontrola dostupnosti je levná, týká se
i ručně kontrolovaných zdrojů a ověření z 28.10.2026 ukázalo, že ji
potřebujeme (odstavec 3.1).

*Stav 29.10.2026: provedeno.* Spouštěč `src/tools/harvest_sources.py`,
knihovna `harvest.py` (tvar nálezu, zápis do fronty, záznam běhů
`data/source_checks.jsonl`), modul registru `source_registry.py` a kontrola
dostupnosti `check_sources.py`; fronta kandidátů má sloupec `signal`, ukazuje
nálezy jednotlivých zdrojů a přijatý návrh předpisu zakládá jako dokument ve
stavu „připravovaný“. Tabulka adaptérů je zatím prázdná, spouštěč tedy všechny
zdroje přeskočí a ohlásí. První kontrola dostupnosti: 62 zdrojů v pořádku,
4 zablokované podle očekávání, 5 zakázaných jsme nestahovali. Šest webů
(Slov-Lex dvakrát, ASTM, IEC, EIGA, Baker McKenzie) odpovídá robotu, který se
poctivě identifikuje, kódem 403; u IEC a EIGA šlo o známou ochranu, u Slov-Lexu
a ASTM o změnu proti ověření ze září. Zda tyto zdroje převést do stavu
`blocked`, rozhodneme při jejich zapojení (Slov-Lex legislatívny proces patří
do etapy E2); jinou identifikaci robota, jež by kontrolu webu obcházela,
nepoužíváme. Kanál RSS VeKLEPu při kontrole neodpověděl včas, jeho rozhraní
JSON ano. Podrobně odstavec 8.

**E1 — Převod stávající automatizace (10 zdrojů).** `eurlex-cellar`,
`esbirka-lod`, `slovlex-linkcheck`, `csn-online`, `normoff-stn`,
`iec-catalogue`, `dvgw-publications`, `eiga-publications`, `hytep`,
`zakonyprolidi`. Stávající skripty se stanou adaptéry spouštěče: místo
souborů `discovered_*.json` budou plnit frontu kandidátů, filtr
`classify_candidate()` a `is_off_topic()` ze skriptu
`add_eurlex_hydrogen_acts.py` se přesune do filtru věcné příslušnosti.
Soubory `discovered_*.json` vzniklé dříve zůstanou vstupem přestavby, nové
však již nepřibudou. Nálezy e-Sbírky, jež nelze přiřadit předpisu
(`doc/AUTOMATION.md`, odstavec 4.1), půjdou do fronty s příznakem k ručnímu
doplnění.

*Stav 04.11.2026: provedeno s výhradami.* Adaptéry pěti zdrojů
(`src/tools/harvest_adapters.py`: EUR-Lex, e-Sbírka, katalog ČSN, registr STN,
HYTEP) spouštěč volá; zakonyprolidi.cz je obsažen v kontrole platnosti
e-Sbírky. Čtyři zdroje spouštěč výslovně odkládá, protože jejich stávající
skripty obcházejí ochranu webů proti robotům nebo web robota odmítá
(Slov-Lex, IEC, EIGA, DVGW); o nich zbývá rozhodnout. Nálezy e-Sbírky se nově
daří přiřadit k předpisu. Ostrý zápis jsme ověřili nad testovací databází;
do živé fronty zatím nevstoupil. Podrobně odstavec 8.7.

**E2 — Včasný signál (5 zdrojů).** `veklep-odok` (A), `slovlex-legislativny-proces`
(A), `psp-snemovni-tisky`, `senat-tisky`, `ep-oeil`. Všechny mají ověřenou
strojově čitelnou cestu (JSON, RSS, hromadná otevřená data). Zavádí do
databáze připravované předpisy a jejich převod na vyhlášené.

*Stav 04.11.2026: provedeno pro čtyři zdroje.* VeKLEP (přes kanál RSS, jeho
rozhraní JSON robota blokuje), sněmovní a senátní tisky a Legislative
Observatory spouštěč volá (`src/tools/harvest_drafts.py`); Slov-Lex
legislatívny proces odkládá, protože web robota odmítá. Návrh, který najde více
zdrojů, je jedním kandidátem. Převod připravovaného předpisu na vyhlášený
zatím proveden není. Podrobně odstavec 8.10.

**E3 — Normy, jen metadata (8 zdrojů).** `ec-harmonised-standards` (A),
`vestnik-unmz`, `unmz-news`, `astm-d03`, `asme-codes`, `cps-tpg`,
`sae-standards`, `vestnik-unms-sr`. Měsíční přírůstky ČSN z Věstníku ÚNMZ
nahradí dotazování po jednotlivých označeních; souhrnné seznamy
harmonizovaných norem doplní vazbu norma → směrnice.

*Stav 05.11.2026: provedeno pro pět zdrojů.* Věstník ÚNMZ, novinky ÚNMZ,
souhrnné seznamy harmonizovaných norem, katalog TPG a normy SAE (přes Crossref)
spouštěč volá (`src/tools/harvest_standards.py`); ASTM, ASME a Věstník ÚNMS SR
odkládá. Normy, jež databáze má, dostávají změny stavu (nové vydání, nahrazení,
zrušení, harmonizace) do mezipaměti norem; do stavů dokumentů se zatím
nepromítají. Podrobně odstavec 8.12.

**E4 — Kanály RSS ministerstev, orgánů a agentur (13 zdrojů).**
`mmr-stavebni-pravo` (A), `mzp-cz` (A), `coi` (A), `otif-rid` (A), `mpo-cz`,
`suip`, `du-rid`, `acer`, `era-railways`, `ehsp`, `mhsr-vodikova-strategia`,
`cizp`, `eru-cz`. Jeden společný adaptér RSS s filtrem podle vyhledávacích
výrazů (odstavec 6); kanály nesou obecné zprávy úřadů, takže přínos závisí
na kvalitě filtru, již bude třeba vyhodnotit na prvních během.

*Stav 05.11.2026: provedeno pro 12 zdrojů.* Kanály čte společný adaptér
(`harvest_standards.rss_items`), u OTIF, Drážního úřadu a SÚIP i s rozšiřujícími
výrazy; dokumenty EHSP a změnu stránky RID Drážního úřadu čtou vlastní adaptéry
(`src/tools/harvest_feeds.py`). Šest kanálů s krátkým oknem se čte týdně.
Strategie MH SR (signál `context`) spouštěč nevolá. Podrobně odstavec 8.13.

**E5 — Sběr z HTML a dohledání na vyžádání (15 zdrojů).** Pravidelně
procházené: `ticr` (A), `hzs-cr` (A), `cmi-oop` (A), `md-adr` (A), `ec-tris`,
`ec-have-your-say`, `european-hydrogen-observatory`,
`dg-ener-hydrogen-gas-market`, `dg-ener-hydrogen`, `nfpa-2`; změnu stránky
lze zjišťovat porovnáním otisku obsahu nebo pole data poslední změny. Na
vyžádání: `sbirka-pp-usc`, `is-eia`, `echa-chem`, `data-europa-search`,
`gesetze-im-internet` — pro ně postačí funkce dohledání volaná z editorského
rozhraní nebo z příkazové řádky, nikoli pravidelný běh.

*Stav 05.11.2026: provedeno.* Pravidelně se procházejí TIČR, HZS ČR, ČMI, MD (ADR)
a Have Your Say (`src/tools/harvest_pages.py`); pět zdrojů k dohledání nabízí
spouštěč volbou `--lookup` (`src/tools/harvest_lookups.py`). TRIS server pro
roboty uzavřel a vede se nově jako zakázaný zdroj; NFPA 2 je odložena; podklady
DG ENER a Observatory (signál `context`) spouštěč nevolá. Podrobně odstavec 8.14.

*Stav 05.11.2026: provedeno.* Tři registry Komise (komitologie, akty
v přenesené pravomoci, dokumenty Komise) čte spouštěč přes rozhraní, jež
používají samy aplikace (`src/tools/harvest_eu_registers.py`); e-Legislativa čeká
na registraci; UNECE, registr Rady EU a BAuA zůstaly za ochranou proti robotům
a kontrolují se ručně. Podrobně odstavec 8.15.

**E6 — Zdroje vyžadující správní krok nebo rozhodnutí (9 zdrojů).**
`e-legislativa` (A) a REST API e-Sbírky (položka `esbirka-lod`) zpřístupní
jedna registrace podáním do datové schránky Ministerstva vnitra; podání je
vhodné učinit hned, protože posouzení trvá až deset pracovních dní a VeKLEP
postupně přestane návrhy pokrývat. `unece-wp29` (A),
`unece-dangerous-goods` (A), `ec-comitology-register` (A), `ec-regdel`,
`council-public-register`, `ec-documents-register`, `ec-nando` a `baua`
jsou za ochranou proti robotům nebo jde o aplikace vykreslované až
v prohlížeči. U aplikací bez ochrany (komitologie, rejstřík aktů v přenesené
pravomoci, registr dokumentů Komise, NANDO) postačí headless prohlížeč, jaký
již používá sklizeň IEC. U webů chráněných proti robotům (`unece.org`, registr
Rady EU, `baua.de`) obcházet ochranu nenavrhujeme: provozovatel jí dává
najevo, že automatizovaný přístup nepřeje. Náhradní cestou je ruční kontrola
(předpisy EHK OSN a ADR se mění zpravidla v dvouletém cyklu), u ADR, RID
a ADN též jejich vyhlášení ve Sbírce mezinárodních smluv přes e-Sbírku.

**Ruční kontrola (12 zdrojů).** Zdroje se stavem `manual_only` (`stage`
„manual“) spouštěč nevolá; vypíše je jednou za čtvrtletí jako kontrolní
seznam s datem poslední kontroly, jejíž výsledek editor zaznamená stejně
jako automatizovaný běh.

**Mimo plán (6 zdrojů).** Zakázané (`prohibited`) a zavržené (`rejected`)
zdroje nevytěžujeme; náhradní cesty jsou uvedeny v jejich poli
`constraints`.

### 4.4 Způsob zapojení zdroje

U každého zdroje volíme způsob zapojení v tomto pořadí:

1. Oficiální API nebo otevřený datový export, je-li dostupný a jeho užití
   povolené.
2. Oficiální kanál RSS, služba upozornění nebo seznam změn.
3. Strukturované procházení webu v mezích podmínek provozovatele
   a `robots.txt`.
4. Ruční rešerše a odborné ověření, zejména u placených norem, metodik
   a právně významných výkladů.

Webová stránka se může změnit, i když její obsah přetrvává; adaptéry proto
mají počítat s náhradními adresami a s chybami přístupu a kontrola
dostupnosti (etapa E0) má jejich selhání zachytit dříve, než se projeví
jako tichý výpadek signálu.

### 4.5 Plánované spouštění

Spouštěč poběží podle pole `cadence`: týdně registry předpisů a návrhů
(etapy E1 a E2), měsíčně normy a kanály orgánů (E3 až E5), čtvrtletně
kontrolní seznam ruční kontroly a měření úplnosti (`doc/DATABASE_SCOPE.md`,
odstavec 6). Pravidelné spouštění (cron nebo časovač systemd na serveru,
z něhož běží databáze) dosud neexistuje a zda je v rozsahu této fáze
projektu, zůstává otevřenou otázkou požadavku R1.9 (`doc/AUTOMATION.md`,
odstavec 8, bod 1). Do jejího rozhodnutí lze spouštěč spouštět ručně se
stejným výsledkem; plánovač se pak omezí na volání téhož příkazu.

### 4.6 Rozhodnutí, jež plán předpokládá

1. **Jediná vstupní brána.** Navrhujeme, aby všechny nálezy vedly do fronty
   kandidátů a nové soubory `discovered_*.json` již nevznikaly (odstavec 4.2,
   bod 1).
2. **Agentní zpracování.** Vrstva z větve `automation` by v tomto tvaru
   nepsala vlastní výstupní soubor, ale doplňovala by kandidáty ve frontě
   o ověřené údaje z plného textu (označení, název, druh, gestor s doslovnými
   citacemi) jako podklad pro editora. Tím by odpadl chybějící článek popsaný
   v `doc/AUTOMATION.md`, odstavec 6.3. Na větvi `master` však dosud platí
   zamítnutí této architektury (`doc/PLAN.md` §5); plán proto na agentní
   vrstvě nezávisí a etapy E0 až E5 lze provést bez ní.
3. **Registrace k REST API e-Sbírky a e-Legislativy** (etapa E6) — podání
   učiní Ministerstvu vnitra člen řešitelského týmu.
4. **Plánovač** (odstavec 4.5) — rozhodnutí přísluší zadavateli.

## 5. Zpracování nálezu

Automatizovaně zachycená změna **není právním posouzením**. Nález ze
sledovaného zdroje se stává kandidátem ve frontě kandidátů
(`/admin/candidates`, `app/candidates_admin.py`), kde jej editoři posuzují;
dokument vznikne až po návrhu jednoho editora a potvrzení druhým. Při
posouzení postupujeme takto:

1. Identifikujeme dokument v jednom nebo více zdrojích a zaznamenáme jeho
   původ.
2. Normalizujeme identifikátor (číslo předpisu ve Sbírce, CELEX nebo ELI,
   označení ČSN, EN nebo ISO, identifikátor metodiky).
3. Ověříme autoritativní znění a samostatně zaevidujeme jeho verze, platnost
   a účinnost (`doc/DATABASE_SCOPE.md`, odstavec 5), včetně přechodných
   ustanovení.
4. Posoudíme relevanci pro konkrétní typ zařízení, činnost a fázi záměru.
5. Vytvoříme vazby mezi právním aktem, prováděcím předpisem, normou,
   metodikou a procesním uzlem.
6. Neověřené vazby, nejasnou použitelnost nebo licenční omezení označíme
   jako otevřený bod (příznak `needs_review` s odůvodněním).

## 6. Vyhledávací výrazy

Vyhledávání nelze omezit na dokumenty obsahující slovo „vodík“; značná část
požadavků plyne z obecných předpisů pro tlaková zařízení, hořlavé plyny,
stavby, nebezpečné věci, životní prostředí nebo měřidla
(`doc/DATABASE_SCOPE.md`, odstavec 3). Pro filtrování kanálů a dotazy do
registrů navrhujeme tyto výrazy:

| Jazyk | Základní výrazy | Rozšiřující oblasti |
|---|---|---|
| čeština | vodík, vodíkový, elektrolyzér, elektrolýza, palivový článek, plnicí stanice | tlaková zařízení, plynová zařízení, hořlavý plyn, ATEX, ochrana před výbuchem, vyhrazená technická zařízení, přeprava nebezpečných věcí, metrologie, jakost paliva |
| angličtina | hydrogen, electrolysis, electrolyser / electrolyzer, fuel cell, hydrogen refuelling / refueling station | pressure equipment, explosive atmospheres, dangerous goods, hydrogen purity, fuel quality, conformity assessment, RFNBO, low-carbon hydrogen |
| němčina | Wasserstoff, Elektrolyseur, Brennstoffzelle, Wasserstofftankstelle | Druckgeräte, Explosionsschutz, Gefahrgut, Genehmigungsverfahren, Wasserstoffqualität |

Výrazy z rozšiřujících oblastí je vhodné kombinovat s konkrétním procesem,
technologií, druhem regulace nebo identifikátorem předpisu; samy o sobě by
patrně přinesly nepřiměřené množství nerelevantních výsledků.

## 7. Výhled: registr jako součást databáze

Registr je dnes souborem JSON. Pro auditovatelné sledování bude patrně
vhodné převést jej do databáze a oddělit **zdroj**, **vstupní bod zdroje**,
**kontrolu** a vazbu **dokument–zdroj**. Následující názvy jsou návrhem, nikoli
popisem současného schématu:

| Entita | Účel | Příklady údajů |
|---|---|---|
| `source` | Identita zdroje. | Označení, název, provozovatel, jurisdikce, role, priorita, věcné okruhy. |
| `source_endpoint` | Jednotlivé weby, rozhraní a kanály zdroje. | Adresa, druh rozhraní, formát, autentizace, licence, stav ověření, četnost. |
| `source_check` | Záznam o každé kontrole. | Čas, výsledek, stav HTTP, počet nových a změněných záznamů, chyba. |
| `document_source` | Původ dokumentu a jeho alternativní umístění. | Dokument, zdroj, adresa, datum zachycení, preferovaný zdroj. |

Tabulka `source_check` by naplnila požadavek zaznamenávat i kontroly, jež nic
nového nepřinesly (`doc/DATABASE_SCOPE.md`, odstavec 6), a `document_source`
požadavek na provenance (tamtéž, odstavec 7, bod 2). Identitu, verze, vazby
a věcné okruhy dokumentů již databáze vede (`Document`, `DocumentVersion`,
vazby `REPEALS`, `AMENDS`, `IMPLEMENTS`).

Proti dnešním polím registru by u zdroje přibyly tyto údaje:

1. **Provozovatel** zdroje (dnes jen v poli `name`).
2. **Věcné okruhy** podle `doc/DATABASE_SCOPE.md`, odstavec 3.
3. **Právní dostupnost** odděleně od technické: licence, možnost vytěžování,
   archivace a zveřejnění textů, požadavky na uvedení zdroje, zpoplatnění
   (dnes souhrnně v poli `constraints`).
4. **Provozní údaje**: poslední úspěšná kontrola, poslední zjištěná změna,
   technický stav a odpovědná osoba.

## 8. Provoz vytěžování

Tento odstavec popisuje, jak se nástroje etapy E0 (odstavec 4.3) používají,
co zaznamenávají a jaký výsledek přinesla jejich první ostrá kontrola. Nástroje
jsou v adresáři `src/tools/` a spouštějí se interpretem hlavního stromu
(`.venv/bin/python`).

### 8.1 Nástroje

| Nástroj | Účel |
|---|---|
| `source_registry.py` | Čtení a zápis registru se zachováním jeho formátu (změna jednoho pole mění jediný řádek), kontrola slovníku hodnot (`validate()`) a výběr zdrojů běhu (`select()`). |
| `harvest.py` | Jednotný tvar nálezu (`Finding`), zápis nálezů do fronty kandidátů, vyhledávací výrazy z odstavce 6 a záznam běhů. |
| `harvest_sources.py` | Spouštěč: vybere zdroje, zavolá jejich adaptéry a nálezy zapíše do fronty. |
| `check_sources.py` | Kontrola dostupnosti všech adres registru. |

Spouštěč vybírá zdroje podle identifikátoru, etapy nebo četnosti:

```
.venv/bin/python src/tools/harvest_sources.py --stage E2            # suchý běh etapy
.venv/bin/python src/tools/harvest_sources.py --cadence weekly --apply
.venv/bin/python src/tools/harvest_sources.py --source veklep-odok --apply --env-file .env.test
.venv/bin/python src/tools/harvest_sources.py --checklist           # ručně kontrolované zdroje
.venv/bin/python src/tools/harvest_sources.py --record imo-imdg --note "beze změny" --found 0
.venv/bin/python src/tools/check_sources.py [--source ID ...] [--apply]
```

Bez volby `--apply` oba nástroje provedou jen suchý běh: spouštěč nálezy
vypíše, ale do databáze nezapíše, kontrola dostupnosti nezmění registr. Běh se
však zaznamená v obou případech, s příznakem, zda šlo o ostrý běh.

Adaptéry deklaruje výslovně tabulka `ADAPTERS` ve spouštěči (identifikátor
zdroje → `modul:funkce`). Adaptér dostane záznam zdroje z registru, sezení HTTP
a čas posledního úspěšného ostrého běhu téhož zdroje a vrací seznam nálezů.
Zdroj bez adaptéru spouštěč přeskočí a ohlásí, stejně jako zdroje ruční kontroly,
zdroje k dohledání na vyžádání (signál `lookup` nebo `context`) a zdroje
zakázané či zavržené. Selhání jednoho zdroje se zaznamená a běh pokračuje
dalším.

### 8.2 Nález a jeho cesta do fronty

Nález nese identifikátor zdroje, druh signálu, klíč kandidáta (je-li odvoditelný),
označení, název, adresu, datum a doslovný úryvek ze zdroje. Nález bez
odvoditelného klíče dostane klíč vlastní ve tvaru `<zdroj>:<identifikátor
položky>` a příznak, že označení předpisu je třeba doplnit ručně; klíč se nikdy
neodhaduje.

Nálezy se signálem `new_document` a `draft` se zapisují do fronty kandidátů
(tabulka `DocumentCandidate`, `/admin/candidates`):

1. Dokument, jejž databáze již obsahuje, se nezapíše a započte se jako známý.
2. Nový kandidát dostane metadata nálezu a jako zdroj identifikátor zdroje
   z registru; sloupec `signal` rozliší návrh předpisu od vyhlášeného dokumentu.
3. Kandidát, jejž již dříve ohlásila kontrola nebo jiný zdroj, dostane nález
   připsaný do svých dokladů (`evidence.findings`, jeden záznam na zdroj); datum
   prvního zachycení zůstává zachováno. Seznam zdrojů, jež dokument zachytily, je
   podkladem pro provenance (`doc/DATABASE_SCOPE.md`, odstavec 7, bod 2).
4. Kandidát, o němž editoři již rozhodli (přijat, zamítnut), se nemění.

Nálezy se signálem `state_change` se zatím jen počítají; do kontroly platnosti
je zapojí etapa E1. Detail kandidáta v editorském rozhraní ukazuje nálezy
jednotlivých zdrojů s datem, adresou a úryvkem; seznam kandidátů lze filtrovat
podle zdroje z registru. Přijatý návrh předpisu (signál `draft`) vznikne jako
dokument ve stavu „připravovaný“.

### 8.3 Záznam běhů

Soubor `data/source_checks.jsonl` nese jeden záznam JSON na řádek a pouze se
připisuje. Rozlišujeme tři druhy záznamů:

| Druh (`kind`) | Zapisuje | Obsah |
|---|---|---|
| `harvest` | `harvest_sources.py` | Zdroj, čas, ostrý či suchý běh, adaptér, čas, od něhož adaptér pokračoval, počet nálezů podle signálu, výsledky zápisu (vloženo, doplněno, ponecháno, známé), případná chyba. |
| `availability` | `check_sources.py` | Zdroj, čas, verdikt a u každé adresy stav HTTP, konečná adresa po přesměrování a výsledek. |
| `manual` | `harvest_sources.py --record` | Zdroj, čas, počet nových dokumentů a poznámka editora. |

Záznam vzniká i tehdy, když běh nic nepřinesl: doložené negativní výsledky jsou
součástí tvrzení o úplnosti (`doc/DATABASE_SCOPE.md`, odstavec 6). Dalšímu běhu
zdroje předá spouštěč čas posledního úspěšného ostrého běhu, takže adaptér může
dotaz omezit na novější položky.

### 8.4 Kontrola dostupnosti

Kontrola stáhne vstupní adresu každého zdroje a adresy z polí `access.endpoint`
a `access.feed`; přeskočí zakázané zdroje (jejich `robots.txt` stahování
zapovídá) a šablony adres. Na jednu doménu posílá nejvýše jeden požadavek za
sekundu a robota identifikuje poctivě (`NAHYC-DP004-harvest`). Každá adresa
dostane výsledek `ok` (2xx), `auth` (401), `blocked` (403, 429 nebo stránka
ochrany proti robotům), `missing` (404, 410), `reachable` (jiná odpověď 4xx,
typicky rozhraní volané bez parametrů), `server_error` (5xx) nebo
`unreachable` (bez odpovědi). Zdroj pak dostane verdikt:

| Verdikt | Význam |
|---|---|
| `ok` | Vstupní adresa odpovídá a žádná další adresa nechybí. |
| `as_expected` | Zdroj vedený jako `blocked` je stále za ochranou nebo za přihlášením. |
| `blocked` | Zdroj, jenž jako `blocked` veden není, odmítá robota. |
| `moved` | Vstupní adresa přesměrovává na jinou doménu. |
| `endpoint_problem` | Vstupní adresa odpovídá, rozhraní nebo kanál ne. |
| `broken` | Vstupní adresa neexistuje nebo neodpovídá. |

Verdikt `ok` říká, že adresa odpovídá, nikoli že je její obsah strojově
použitelný: aplikace vykreslovaná až v prohlížeči vrací obal stránky s kódem
200. S volbou `--apply` dostanou zdroje s verdiktem `ok` nebo `as_expected`
dnešní datum ověření ve stavovém souboru `data/source_verification.json`;
hodnotu `null` (zdroj v aktivním používání) kontrola ponechá. Registr sám
nemění: přesunutou nebo nefunkční adresu má opravit člověk.

### 8.5 Výsledek první kontroly (28.10.2026)

Kontrola proběhla 28.10.2026 mezi 22:55 a 22:57 UTC nad 73 zdroji a 113
adresami; pět zakázaných zdrojů jsme nestahovali. Výsledky adres: 99 `ok`,
11 `blocked`, po jedné `reachable`, `auth` a `unreachable`. Verdikty zdrojů:

| Verdikt | Počet | Zdroje |
|---|---|---|
| `ok` | 62 | Ostatní zdroje; mezi nimi i pět zdrojů vedených jako `blocked` kvůli aplikaci vykreslované v prohlížeči (e-Legislativa, rejstřík komitologie, rejstřík aktů v přenesené pravomoci, registr dokumentů Komise, NANDO) |
| `as_expected` | 4 | `unece-wp29`, `unece-dangerous-goods`, `council-public-register`, `baua` (HTTP 403) |
| `blocked` | 6 | `slovlex-linkcheck`, `slovlex-legislativny-proces` (vstupní adresa i kanál RSS), `astm-d03`, `iec-catalogue`, `eiga-publications`, `bakermckenzie-hydrogen-tracker` (HTTP 403) |
| `endpoint_problem` | 1 | `veklep-odok` — kanál RSS nedoběhl do 20 s, rozhraní JSON odpovědělo |
| `moved`, `broken` | 0 | — |

Kontrola obnovila datum `verified_at` u 23 zdrojů. Ze šesti zdrojů, jež nově
odmítají robota, je ochrana u IEC (AWS WAF, kvůli němuž stávající sklizeň
`harvest_iec_publications.py` používá headless prohlížeč) a u EIGA (stávající
modul `src/sites/eiga.py` volí upravený dotaz) známá a v registru popsaná; u Slov-Lexu a ASTM jde o změnu
proti ověření z 20.09.2026, kdy oba zdroje strojově čitelný přístup nabízely.
Zjištění jsme u všech šesti připsali do pole `constraints`, stav jsme však
nezměnili; rozhodneme o něm při zapojení zdroje. Zvlášť se to týká zdroje
`slovlex-legislativny-proces`, jenž má prioritu A a patří do etapy E2. Jinou
identifikaci robota, jež by kontrolu webu obcházela, nepoužíváme: provozovatel
jí dává najevo, že automatizovaný přístup nepřeje, a správnou cestou je patrně
požádat jej o přístup nebo zdroj sledovat ručně.

### 8.6 Nasazení a ověření

Etapa E0 je na větvi `feature/harvest-e0`, odvozené z větve
`feature/h2db-sources`; slučovat ji lze až po ní. Živou databázi `h2regdocs`
etapa zatím nezměnila. Sloupec `signal` tabulky `DocumentCandidate` se do ní
doplní sám při prvním ostrém běhu spouštěče nebo skriptu `import_candidates.py`
proti živé databázi (`candidates.ensure_schema()`); jde o přidaný sloupec, jenž
smí zůstat prázdný, před tímto během je však podle zvyklosti projektu vhodné
pořídit zálohu do adresáře `backups/`. Do té doby editorské rozhraní funguje
i bez sloupce.

Etapu ověřují testy `tests/test_source_registry.py` (včetně kontroly, že vložený
registr je konzistentní a zapisuje se beze změny), `tests/test_harvest.py`,
`tests/test_harvest_sources.py`, `tests/test_check_sources.py` a nový scénář
v `tests/test_candidates_admin.py` (návrh předpisu nalezený zdrojem až po
dokument ve stavu „připravovaný“, nad databází `h2regdocs_test`). Testy se obejdou
bez síťového přístupu. Celý běh `src/tools/run_tests.py` 29.10.2026 prošel
(unit, integrační, smoke a prohlížečové testy). Vzhled nového bloku s nálezy
v detailu kandidáta ověřuje jen test obsahu stránky; snímek obrazovky jsme
nepořídili.

### 8.7 Etapa E1 (04.11.2026)

Etapa převedla stávající automatizaci pod spouštěč. Adaptéry jsou v modulu
`src/tools/harvest_adapters.py` a používají funkce skriptů, jež nahrazují;
způsob dotazování zdrojů nemění. Jeden zdroj může mít více adaptérů, jeden na
každý druh nálezu:

| Zdroj | Adaptér | Co přináší |
|---|---|---|
| `eurlex-cellar` | `eurlex_new` | Závazné akty EU (CELEX R, L, D) s „hydrogen“ nebo „RFNBO“ v názvu, bez vzorů chemických a správních nálezů ze skriptu `add_eurlex_hydrogen_acts.py`; klíč `EU:rok/číslo` z čísla CELEX. Klasifikaci jazykovým modelem adaptér nepoužívá: nejisté případy posoudí editor ve frontě. |
| `eurlex-cellar` | `validity_eu` | Platnost aktů EU v databázi z Cellaru (funkce `check_validity.eu_status()`). |
| `esbirka-lod` | `esbirka_new` | České předpisy, jež databáze nemá a jejichž poslední znění obsahuje slovo „vodík“ a je účinné (viz níže). |
| `esbirka-lod` | `validity_cz` | Platnost českých předpisů v databázi z e-Sbírky, zrušující předpis ze zakonyprolidi.cz (`check_validity.cz_status()`). |
| `csn-online` | `csn_state` | Platnost norem ČSN v databázi z bezplatného katalogu ČSN. |
| `normoff-stn` | `normoff_state` | Platnost norem STN v databázi z registru ÚNMS SR. |
| `hytep` | `hytep_new` | Dokumenty ze dvou seznamů HYTEP; nemají označení, databáze je zná podle adresy. |

Kontroly platnosti procházejí jen dokumenty, jejichž záznam v mezipaměti chybí
nebo je starší než 30 dní. Změny stavu zapisuje ostrý běh do mezipaměti
kontroly platnosti (`data/validity_cache.json`), odkud je do stavů dokumentů
promítá `backfill_document_states.py` jako dosud; stav norem jde do nové
mezipaměti `data/norm_validity_cache.json`, protože stavy norem databáze zatím
nerozlišuje (`doc/DATABASE_SCOPE.md`, odstavec 5). Katalog ČSN i registr STN jsou
určeny pro cílené dotazy, oba zdroje proto mají četnost „na vyžádání“
a pravidelný běh je nevolá; volba `--limit N` omezí zkušební běh na N dokumentů.

**Odložené zdroje.** Spouštěč je vynechá a důvod ohlásí (tabulka `DEFERRED`):

1. `slovlex-linkcheck` — Web od 28.10.2026 odmítá poctivě identifikovaného
   robota kódem 403 (odstavec 8.5).
2. `iec-catalogue` — Stávající sklizeň prochází ochranou AWS WAF Bot Control
   pomocí headless prohlížeče.
3. `eiga-publications` — Stávající modul se ochraně WAF vyhýbá upraveným
   dotazem.
4. `dvgw-publications` — Stávající sklizeň se vydává za prohlížeč (hlavička
   User-Agent).

U bodů 2 až 4 jde o obcházení ochrany, jíž provozovatel dává najevo, že
automatizovaný přístup nepřeje. Do pravidelného běhu je proto bez rozhodnutí
nezapojujeme; náhradou pro IEC je patrně webstore `webstore.iec.ch`, jenž je
čitelný bez prohlížeče a jehož `robots.txt` nic nezakazuje (odstavec 3.1).
Zdroj `zakonyprolidi` není samostatně spouštěn, protože jej využívá adaptér
`validity_cz`.

**Přiřazení nálezů e-Sbírky k předpisu.** Dosavadní screening vracel zásahy do
textu (fragmenty), u nichž neuměl určit předpis (`doc/AUTOMATION.md`,
odstavec 4.1). Ověřením jsme zjistili, že fragment je v otevřených datech
připojen k uzlu ELI svého znění vlastností `obsahuje-fragment` (binární soubor
o krok dál vlastností `má-binární-soubor`) a že adresa uzlu nese rok, číslo
a datum znění (`…/eli/cz/sb/2015/294/2025-07-01/dokument/…`). Adaptér proto
nejprve najde všechny uzly se slovem „vodík“, seskupí je podle předpisu a znění,
u předpisů, jež databáze nemá, zjistí jejich poslední znění a konec jeho
účinnosti, a ponechá jen předpisy, jejichž poslední znění slovo obsahuje
a dosud platí. Dosavadní screening měl navíc limit 100 výsledků a odpověď
ořezával, aniž by to ohlásil; adaptér oříznutí odpovědi považuje za chybu.

**První běhy (04.11.2026).** Suché běhy nad živou databází a ostrý běh nad
`h2regdocs_test`:

| Adaptér | Výsledek |
|---|---|
| `eurlex_new` | 15 závazných aktů, všechny již v databázi. |
| `validity_eu`, `validity_cz` | Žádný dokument ke kontrole (mezipaměť z 27.10.2026 je mladší než 30 dní). |
| `esbirka_new` | Slovo „vodík“ obsahuje 364 předpisů (8 411 míst v textu ve všech zněních); z nich 185 předpisů databáze nemá a jejich poslední znění je účinné. Ostrý běh vložil 177 kandidátů a u 8 kandidátů, jež již ohlásil uzávěr citací, nález připsal k dokladům. |
| `hytep_new` | 19 dokumentů, z toho 1 nový („Politicko-strategický, legislativní a nelegislativní rámec EU pro rozvoj…“). |
| `csn_state` | 39 norem ČSN v databázi: 7 zrušených (mj. ČSN EN 1717, ČSN EN 50128, ČSN EN 50129, ČSN EN 62282-3-200), ostatní platné. |
| `normoff_state` | Zkušební běh na 5 normách (397 STN v databázi): u 4 nezjištěno, viz níže. |

Opakovaný ostrý běh nad testovací databází nic nevložil a jen obnovil doklady
(185 kandidátů e-Sbírky, 1 HYTEP); bod, od něhož adaptér pokračuje, se
posunul. Záznam běhu nese název databáze, takže běh nad testovací databází
neovlivní běhy nad živou.

Mezi 185 předpisy e-Sbírky jsou dokumenty věcně patrně velmi cenné, jež
databáze dosud nemá: například 87/2025 Sb. (vodíková přepravní soustava),
369/2025 Sb. (výrobna vodíku), 42/2025 Sb. (dodání vodíku na čerpací stanici),
413/2025 Sb. (obsah vodíku ve směsi plynu) nebo 443/2025 Sb. (transpozice
směrnice (EU) 2024/1788). Vedle nich je však i šum: chemické tabulky
expozičních limitů, sazebníky, rozbory potravin a 17 předpisů z let 1925 až
1989. Značnou část tvoří novely. Výběr nefiltrujeme podle roku ani podle počtu
výskytů; posouzení přísluší editorům, frontu je však vhodné procházet
s vědomím, že jde zhruba o 185 kandidátů najednou. Rozbor těchto kandidátů
a návrh, jak šum omezit, uvádíme v odstavci 8.8.

**Otevřené body.**

1. **Ostrý běh proti živé databázi.** Dosud neproběhl. Doplní do tabulky
   `DocumentCandidate` sloupec `signal` a vloží zhruba 186 kandidátů; před ním
   je vhodné pořídit zálohu do `backups/` a v živé databázi musí existovat
   alespoň dva editorské účty (`src/db/dbuser_add.py`), jinak kandidáty nikdo
   nepřijme.
2. **Odložené zdroje** (IEC, EIGA, DVGW, Slov-Lex) — rozhodnutí, zda je
   zapojit, nahradit jinou cestou (webstore IEC), nebo sledovat ručně.
3. **Označení norem STN.** Řada STN je v databázi zapsána s datem vydání
   (`STN 07 8304/ - 1989.01`); registr ÚNMS takové označení přesně nenajde.
   Označení neupravujeme odhadem, protože by se tím mohl převzít stav jiného
   vydání normy.
4. **Stavy norem v databázi.** Výsledky kontroly ČSN a STN zatím zůstávají
   v mezipaměti; jejich promítnutí do stavů dokumentů předpokládá rozšíření
   stavů podle `doc/DATABASE_SCOPE.md`, odstavec 5.
5. **Dosavadní skripty.** `screen_eurlex.py`, `screen_esbirka.py`
   a skripty `add_*` zůstávají v repozitáři a soubory `discovered_*.json`
   zůstávají vstupem přestavby; nové nálezy však již vedou do fronty
   kandidátů.

### 8.8 Šum v nálezech e-Sbírky a návrh jeho omezení

Všech 185 předpisů, jež adaptér `esbirka_new` 04.11.2026 nalezl, jsme
roztřídili; rozbor je v souboru `data/esbirka_candidates_20261104.csv` (klíč,
název ze zakonyprolidi.cz, rok, druh, počet výskytů v posledním znění, z toho
v novelizačních bodech a v přílohách, měněný předpis a pásmo). Pro třídění
jsme využili strukturu otevřených dat: adresa uzlu, v němž se slovo vyskytuje,
prozrazuje, zda jde o novelizační bod (`…/dokument/novela/…`) nebo o přílohu
(`…/dokument/prilohy/…`). Toto vodítko je spolehlivější než název předpisu,
jenž jsme použili jen doplňkově.

| Skupina | Počet | Charakter |
|---|---|---|
| Novely předpisu, jenž je sám kandidátem | 63 | Novela vložila zmínku o vodíku do předpisu, jenž je mezi kandidáty také (například osm novel nařízení vlády č. 361/2007 Sb.). |
| Novely předpisu, jejž databáze má | 11 | Například 42/2025 Sb. a 172/2018 Sb. (zákon o ochraně ovzduší), 223/2025 Sb. a 469/2023 Sb. (energetický zákon), 152/2017 Sb. (zákon o pohonných hmotách). |
| Ostatní novely | 10 | Čtyři novely předpisů mimo databázi (potraviny, zemědělský půdní fond), šest novel, u nichž měněný předpis z názvu určit nelze (mj. hromadné změnové zákony). |
| Úplná znění | 2 | Vyhlášená úplná znění zákonů č. 353/1999 Sb. a č. 76/2002 Sb. |
| Název ve věcném rozsahu | 28 | Například 108/2011 Sb. (měření plynu), 146/2024 Sb. (požadavky na výstavbu), 211/2018 Sb. (technické prohlídky vozidel), 488/2021 Sb. (připojení k plynárenské soustavě), 516/2020 Sb. (požadavky na pohonné hmoty), 328/2022 Sb. (záruky původu energie). |
| Název mimo rozsah, zmínka v textu nebo v přílohách | 41 | Převážně šum (mýtné, daně z příjmů, radiační ochrana), ale i předpisy patrně relevantní: 361/2007 Sb. (ochrana zdraví při práci), 226/2015 Sb. (zóny havarijního plánování), 293/2003 Sb. (výbušniny), 266/2025 Sb. (kritická infrastruktura). |
| Zjevně mimo rozsah | 30 | Programy statistických zjišťování, smlouvy o volném obchodu, klasifikace produkce, sazebníky, seznam zdravotních výkonů, potraviny, léčiva, kosmetika, hnojiva. |
| Předpisy z let 1925–1989 | 16 | Převážně přílohy Mezinárodní úmluvy o přepravě zboží po železnicích (předchůdce RID) a obchodní úmluvy; e-Sbírka u nich konec účinnosti neuvádí. |

Z rozboru plyne, že šum nelze omezit jediným pravidlem. Filtr podle roku by
vyřadil i předchůdce RID, filtr podle názvu by vyřadil nařízení vlády
o ochraně zdraví při práci a filtr podle příloh i vyhlášku o vykazování
energie. Navrhujeme proto pět kroků, z nichž žádný kandidáta beze stopy
nezahodí:

1. **Novely připojit k předpisu, jejž mění.** Novelu, jejíž všechny výskyty leží
   v novelizačních bodech (nebo jejíž název zní „…, kterým se mění …“
   a novelizační body obsahuje), nevkládat jako samostatného kandidáta.
   Měněný předpis určit z názvu (`citation_closure.own_keys()`). Je-li měněný
   předpis kandidátem, připsat novelu k jeho dokladům („zmínku o vodíku vložila
   novela X“); má-li jej databáze, zaznamenat ji jako změnu dokumentu
   v databázi (nový druh nálezu, jenž editorovi nabídne vazbu `AMENDS`
   a kontrolu, zda databáze nepotřebuje nové znění). Totéž platí pro vyhlášená
   úplná znění, jež patří k základnímu předpisu. Postup odpovídá uzávěru
   citací, jenž předpisy citované převážně jako novela rovněž nenavrhuje
   (`doc/CITATION_CLOSURE.md`). Dotkne se to 76 předpisů.
2. **Zjevně nesouvisející druhy vyřadit se záznamem.** Seznam vzorů názvů
   (statistická zjišťování, smlouvy o volném obchodu, klasifikace produkce,
   sazebníky, potraviny, léčiva, kosmetika, hnojiva a další), odvozený z této
   dávky stejně jako seznam vzorů u EUR-Lexu (`add_eurlex_hydrogen_acts.py`).
   Vyřazené předpisy zapsat do souboru `data/esbirka_not_imported.json`
   s uvedeným vzorem, nikoli zahodit; seznam vzorů revidovat při každé větší
   změně výsledků. Na této dávce vzory zachytily 30 předpisů a ruční kontrolou
   všech 30 názvů jsme mezi nimi relevantní předpis nenašli.
3. **Zbylé kandidáty rozdělit do dvou pásem.** Pásmo 1 tvoří předpisy, jejichž
   název obsahuje výraz věcných okruhů z `doc/DATABASE_SCOPE.md`, odstavec 3
   (energetika, plyn, paliva, emise, vozidla, doprava, nebezpečné věci, tlaková
   a plynová zařízení, požární ochrana, stavby, havárie, metrologie a další);
   pásmo 2 ostatní. Fronta kandidátů by pásmo 1 ukazovala ve výchozím zobrazení
   a pásmo 2 v samostatném filtru, k občasnému projití; z pásma 2 nic
   automaticky nevypadne.
4. **U historických předpisů ověřit platnost, nikoli rok.** Pro předpisy, u nichž
   e-Sbírka konec účinnosti neuvádí, zkusit zrušující předpis na zakonyprolidi.cz
   (`check_validity.repealing_act()`, jak to již dělá kontrola platnosti);
   předpis, jehož zrušení se potvrdí, do fronty nevložit, ostatní zařadit do
   pásma 2.
5. **Řadit podle pásma a počtu výskytů.** Ve frontě uvést nejprve pásmo 1,
   v něm předpisy s více výskyty v posledním znění.

Výsledek na dávce ze 04.11.2026 by byl tento: 28 kandidátů v pásmu 1,
51 v pásmu 2 (z toho 16 historických k ověření), 76 nálezů připojených
k jiným předpisům a 30 předpisů vyřazených se záznamem. Editor by tak místo
185 kandidátů nejprve posuzoval 28.

Návrh jsme provedli téhož dne; pravidla, jak jsou implementována, a jejich
výsledek popisuje odstavec 8.9. Slovník okruhů
pro pásmo 1 i seznam vzorů jsou heuristiky odvozené z jediné dávky; po prvních
týdnech provozu je bude třeba ověřit podle toho, jak editoři kandidáty
skutečně rozhodnou. Stejný postup se patrně uplatní i u kanálů RSS etapy E4,
jež nesou obecné zprávy úřadů.

### 8.9 Omezení šumu: provedení (04.11.2026)

Návrh z odstavce 8.8 je proveden v adaptéru `esbirka_new`
(`src/tools/harvest_adapters.py`, funkce `classify_act()`), v zápisu nálezů
(`src/tools/harvest.py`, `src/tools/candidates.py`) a ve frontě kandidátů
(`app/candidates_admin.py`). Na větvi `feature/esbirka-noise`.

**Pravidla.** Každý předpis, jejž adaptér nalezne (databáze jej nemá, jeho
poslední znění obsahuje slovo „vodík“ a je účinné), projde těmito pravidly
v uvedeném pořadí:

1. **Vyřazení podle vzoru názvu.** Název odpovídá některému ze vzorů
   `DENY_PATTERNS`: programy statistických zjišťování, smlouvy o volném obchodu,
   klasifikace produkce, seznam zboží, sazebníky, seznam zdravotních výkonů,
   potraviny, léčiva, kosmetika, hnojiva, agrochemické zkoušení, zemědělský
   půdní fond, oceňovací vyhláška, digitální technická mapa, obsahové náplně
   živností, původ zboží, dohody o přidružení k Evropským společenstvím, obchod
   s vojenským materiálem. Předpis se vyřadí a vzor se uvede jako důvod.
2. **Novela.** Předpis je novelou, leží-li všechny výskyty slova v jeho
   posledním znění v novelizačních bodech (`…/dokument/novela/…`), nebo zní-li
   jeho název „…, kterým (kterou) se mění …“ či „… o změně …“ a alespoň jeden
   výskyt v novelizačních bodech leží. Měněné předpisy se čtou z názvu
   (`citation_closure.own_keys()`). Pak:
   - Má-li měněný předpis databáze, vznikne nález druhu `amendment` („novela
     dokumentu v databázi“) s identifikátory měněných dokumentů; přijetí
     takového kandidáta založí dokument s vazbou `AMENDS` na každý z nich.
     Pásmo 1.
   - Je-li měněný předpis mezi nalezenými, novela samostatným kandidátem není;
     připojí se k nálezu měněného předpisu (pole `amended_by`, v detailu
     kandidáta „Zmínku vložily nebo mění novely“). Je-li měněný předpis vyřazen,
     vyřadí se s ním i novela.
   - Jinak zůstane novela kandidátem v pásmu 2 s poznámkou, který předpis
     mění, nebo že jej z názvu určit nelze.
3. **Úplné znění.** Název začíná „Úplné znění …“. Má-li databáze vyhlašovaný
   předpis, úplné znění se vyřadí s odkazem na něj; jinak se s ním naloží jako
   s novelou (připojí se k předpisu, je-li mezi nalezenými).
4. **Předpis z doby před rokem 1990.** Adaptér zkusí zrušující předpis na
   zakonyprolidi.cz (`check_validity.repealing_act()`); potvrdí-li se zrušení,
   předpis se vyřadí s datem a zrušujícím předpisem jako důvodem, jinak jde do
   pásma 2 s poznámkou.
5. **Pásmo.** Ostatní předpisy jsou v pásmu 1, obsahuje-li název výraz věcných
   okruhů z `doc/DATABASE_SCOPE.md`, odstavec 3 (vodík, elektrolýza, palivové
   články, plnicí a čerpací stanice, pohonné hmoty a paliva, energie, plyn,
   elektřina, teplárenství, emise, ovzduší, skleníkové plyny, obnovitelné zdroje,
   biopaliva, vozidla, pozemní komunikace, silniční a drážní doprava, železnice,
   přeprava, nebezpečné věci, látky a zboží, tlaková a plynová zařízení,
   vyhrazená technická zařízení, výbuch a výbušniny, požární ochrana,
   bezpečnost a ochrana zdraví při práci, stavby a výstavba, územní plánování,
   posuzování vlivů, integrovaná prevence, havárie a havarijní plánování,
   chemické látky, metrologie a měřidla, jakost, technické požadavky, kritická
   infrastruktura); ostatní v pásmu 2.

Vyřazené předpisy se zapisují do souboru `data/harvest_not_imported.json`
(po zdrojích: klíč, název, adresa, důvod, datum prvního a posledního zachycení),
takže zůstávají dohledatelné a vzory lze revidovat. Názvy předpisů adaptér bere
z fronty kandidátů, má-li je tam, jinak ze zakonyprolidi.cz.

**Fronta kandidátů.** Tabulka `DocumentCandidate` má sloupce `tier` (pásmo)
a `occurrences` (počet výskytů v posledním znění); doplní je migrace
v `candidates.ensure_schema()`. Seznam kandidátů ukazuje ve výchozím
zobrazení pásmo 1 (sem patří i kandidáti z kontrol, kteří pásmo nemají),
filtr „pásmo“ nabízí pásmo 2 a obě pásma i s počty. Řadí se nejprve návrhy
k přijetí, pak podle pásma, počtu citací a počtu výskytů. Kandidát pásma 2 nese
v seznamu označení „pásmo 2“; detail uvádí pásmo, počet výskytů, poznámku,
připojené novely a u novely dokumentu v databázi měněné dokumenty. Opakovaný
běh obnoví pásmo a počet výskytů a zástupný název („N/RRRR Sb.“) nahradí
skutečným; název, jejž upravil editor, ponechá.

**Výsledek (04.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test` dávají shodný výsledek. Ze 185 předpisů:

| Výsledek | Počet |
|---|---|
| Pásmo 1 — nový dokument | 27 |
| Pásmo 1 — novela dokumentu v databázi | 11 |
| Pásmo 2 — nový dokument | 44 |
| Připojeno k nálezu měněného předpisu | 47 |
| Vyřazeno podle vzoru názvu | 38 |
| Vyřazeno jako novela vyřazeného předpisu | 8 |
| Vyřazeno jako zrušený historický předpis | 1 |
| Vyřazeno jako úplné znění předpisu v databázi | 1 |

Osm z nalezených předpisů již bylo kandidáty z uzávěru citací; nález se jim
připsal (šest v pásmu 1, dva v pásmu 2). Editor tedy ve výchozím zobrazení
posuzuje 38 kandidátů ze sledovaného zdroje, nikoli 185. Mezi novelami
dokumentů v databázi jsou například 87/2025 Sb. (67 výskytů; novela
energetického zákona č. 458/2000 Sb.), 382/2021 Sb. (podporované zdroje
energie) a 42/2025 Sb. a 172/2018 Sb. (ochrana ovzduší); v pásmu 1 například
přílohy RID (29/1998 Sb., 60/1999 Sb.), 146/2024 Sb. (požadavky na výstavbu),
328/2022 Sb. (záruky původu energie), 488/2021 Sb. (připojení k plynárenské
soustavě) a 361/2007 Sb. (ochrana zdraví při práci, s osmi připojenými
novelami). Z 16 historických předpisů se zrušení potvrdilo u jediného
(103/1949 Sb., zrušen 01.09.1953); ostatní jsou v pásmu 2.

**Omezení.** Vzory i slovník okruhů jsou odvozeny z jediné dávky a pásmo 1
zahrnuje i předpisy, jež název řadí do okruhů jen volně (například předpisy
o mírovém využívání jaderné energie podle výrazu „energ“). Po prvních týdnech
provozu je bude třeba porovnat s rozhodnutími editorů a upravit. Do živé
fronty dosud nic nevstoupilo (odstavec 8.7, otevřené body).

### 8.10 Etapa E2 (04.11.2026)

Etapa přinesla do fronty kandidátů **návrhy předpisů v legislativním procesu**
(signál `draft`), tedy včasný signál o tom, co se teprve připravuje. Adaptéry
jsou v modulu `src/tools/harvest_drafts.py`:

| Zdroj | Adaptér | Co čte |
|---|---|---|
| `veklep-odok` | `veklep_rss` | Kanál RSS novinek VeKLEPu: zhruba 17 posledních materiálů (asi dva týdny), u každého název, předkladatel, důvod předložení a identifikátor materiálu (PID). |
| `psp-snemovni-tisky` | `psp_bills` | Otevřená data Poslanecké sněmovny (`tisky.zip`, `sbirka.zip`, `poslanci.zip`): návrhy zákonů (vládní a ostatní) aktuálního volebního období, jež Sněmovna dosud neprojednala, se stavem projednávání a s předpisy, jež tisk mění nebo ruší (tabulka `sb_pre`). |
| `senat-tisky` | `senate_bills` | Senátní tisky z otevřených dat Sněmovny (`se_tisk.zip`, vazba `psp2senat`): návrhy zákonů aktuálního funkčního období Senátu. Web Senátu robotům přístup zapovídá. |
| `ep-oeil` | `oeil_procedures` | Export RSS Legislative Observatory pro „hydrogen“: legislativní postupy (COD, CNS, DEA), každý ověřený v otevřeném API Parlamentu. |

**Jeden návrh, jeden kandidát.** Český návrh dostane klíč
`DRAFT-CZ:eklep:<PID>`, má-li materiál v eKLEP (tabulka `tisk_eklep` připojuje
k materiálu sněmovní tisk, tabulka `psp2senat` senátní tisk ke sněmovnímu),
jinak `DRAFT-CZ:psp:<tisk>` nebo `DRAFT-CZ:senat:<tisk>`; postup EU klíč
`DRAFT-EU:<číslo postupu>`. Nálezy VeKLEPu, Sněmovny a Senátu o témže návrhu
se tak setkají u jednoho kandidáta.

**Pravidla výběru.** Do fronty vstupuje jen návrh, jenž se databáze týká:

1. **Pásmo 1** — Návrh mění nebo ruší dokument, jejž databáze má (u tisků podle
   tabulky `sb_pre`, u VeKLEPu podle předpisů uvedených v názvu), nebo jeho
   název obsahuje základní výraz k vodíku (odstavec 6).
2. **Pásmo 2** — Název obsahuje výraz věcných okruhů (týž slovník jako
   v odstavci 8.9, pravidlo 5).
3. **Ostatní návrhy** do fronty nevstupují a nezapisují se ani mezi vyřazené:
   jde o zbytek legislativy, nikoli o nález, jejž by vyřadil filtr.

Návrh, jenž mění dokumenty databáze, nese jejich identifikátory
(`amends_ids`); přijetím vznikne dokument ve stavu „připravovaný“ s vazbami
`AMENDS` na ně. U postupů EU je rozhodující, zda je postup uzavřen: uzavřen je,
nese-li v datech Parlamentu událost vyhlášení v Úředním věstníku. Akty
v přenesené pravomoci (DEA) Parlament jen přezkoumává a tuto událost nikdy
nemají; postup DEA proto považujeme za uzavřený, neproběhla-li v něm žádná
událost po dobu 180 dní (lhůta k námitce činí dva plus dva měsíce). Bez tohoto
pravidla se jako otevřené jevily i postupy z let 2017 až 2023, mezi nimi
metodiky RFNBO, z nichž vzešla nařízení (EU) 2023/1184 a 2023/1185, jež databáze
obsahuje. Postupy z vlastního podnětu Parlamentu (INI) a další nelegislativní
druhy adaptér vynechává.

**Výsledek (04.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test`:

| Zdroj | Nálezy | Výsledek zápisu |
|---|---|---|
| VeKLEP | 1 | 1 nový kandidát (pásmo 2: novela vyhlášky o registraci vozidel) |
| Sněmovní tisky | 34 (ze 143 neprojednaných návrhů zákonů období) | 34 nových kandidátů |
| Senátní tisky | 4 | 4 nálezy připsané ke kandidátům ze Sněmovny |
| Legislative Observatory | 9 (z 59 legislativních postupů pro „hydrogen“) | 9 nových kandidátů |

Celkem 44 kandidátů: 28 českých a 9 evropských v pásmu 1, 7 českých v pásmu 2.
Všech 28 českých návrhů v pásmu 1 mění dokument databáze; jde mimo jiné
o novely energetického zákona, zákona o pozemních komunikacích, zákona
o provozu na pozemních komunikacích, zákona o podmínkách provozu vozidel,
zákona o technických požadavcích na výrobky, zákona o chemických látkách,
zákona o odpadech, ale také zákoníku práce či zákona o spotřebních daních.
Databáze tyto obecné předpisy obsahuje, protože se na vodíková zařízení
vztahují; jejich novely se však vodíku často netýkají, a pásmo 1 proto
zahrnuje i návrhy, jež editor patrně zamítne. Mezi návrhy EU jsou například
revize směrnic (EU) 2018/2001, (EU) 2019/944 a (EU) 2024/1788 (2025/0400(COD)),
hlavních směrů pro transevropské energetické sítě (2025/0399(COD)) a zahrnutí
vodíku mezi referenční paliva nesilničních mobilních strojů (2026/0294(COD)).

**Zjištění při provádění.**

1. **Rozhraní JSON VeKLEPu robota blokuje** stránkou „Požadavek byl
   zablokován“, a to s kódem HTTP 200. Kontrola dostupnosti z etapy E0 ji proto
   vyhodnotila jako funkční; nově takové stránky rozpoznává (`check_sources.py`,
   `BLOCK_PAGE_MARKERS`). Kanál RSS téhož webu robota pouští; zachycuje však jen
   zhruba dva týdny, týdenní běh je proto nutný.
2. **VeKLEP neuvádí kódování** odpovědi v hlavičce; kanál se čte jako bajty,
   aby rozhodla deklarace XML.
3. **Sněmovní data** nesou vše potřebné bez procházení webu: stav projednávání,
   vazbu na materiál VeKLEPu, předpisy, jež tisk mění, i předpis Sbírky, jenž
   z tisku vzešel. Volební období se určuje z tabulky orgánů
   (`PSP10` = 10. období).

**Otevřené body.**

1. **Převod připravovaného předpisu na vyhlášený.** Tabulka `sbirka` váže
   předpis Sbírky k tisku, z něhož vzešel; po vyhlášení by tedy šlo přijatý
   návrh (dokument ve stavu „připravovaný“) automaticky propojit s vyhlášeným
   předpisem. Zatím to provedeno není.
2. **Slov-Lex legislatívny proces** zůstává odložen (odstavec 8.5).
3. **Novely obecných předpisů** v pásmu 1 (výše): po prvních rozhodnutích
   editorů posoudit, zda je neodsunout do pásma 2, pokud jejich název ani text
   vodík nezmiňuje.

### 8.11 Souhrn stavu a postup prvního ostrého běhu (04.11.2026)

| Etapa | Stav | Zdroje ve spouštěči | Odloženo |
|---|---|---|---|
| E0 | provedeno | — (spouštěč, záznam běhů, kontrola dostupnosti) | — |
| E1 | provedeno | `eurlex-cellar`, `esbirka-lod`, `csn-online`, `normoff-stn`, `hytep` | `slovlex-linkcheck`, `iec-catalogue`, `eiga-publications`, `dvgw-publications` |
| E2 | provedeno | `veklep-odok`, `psp-snemovni-tisky`, `senat-tisky`, `ep-oeil` | `slovlex-legislativny-proces` |
| E3 | provedeno (5. 11.) | `vestnik-unmz`, `unmz-news`, `ec-harmonised-standards`, `cps-tpg`, `sae-standards` | `astm-d03`, `asme-codes`, `vestnik-unms-sr` |
| E4 | provedeno (5. 11.) | `acer`, `mpo-cz`, `eru-cz`, `mmr-stavebni-pravo`, `mzp-cz`, `suip`, `cizp`, `coi`, `era-railways`, `ehsp`, `du-rid`, `otif-rid` | — (`mhsr-vodikova-strategia` jen podklad) |
| E5 | provedeno (5. 11.) | `ticr`, `hzs-cr`, `cmi-oop`, `md-adr`, `ec-have-your-say`; dohledání: `sbirka-pp-usc`, `is-eia`, `echa-chem`, `data-europa-search`, `gesetze-im-internet` | `nfpa-2`; `ec-tris` zakázán |
| E6 | provedeno (5. 11.) | `ec-comitology-register`, `ec-regdel`, `ec-documents-register` | `e-legislativa` (registrace); `unece-wp29`, `unece-dangerous-goods`, `council-public-register`, `baua` převedeny na ruční kontrolu |

**Celkem po dokončení plánu.** Ze 78 zdrojů registru spouštěč pravidelně čte 34
(39 adaptérů), 5 dalších nabízí k dohledání na vyžádání (`--lookup`), 16 se
kontroluje ručně (`--checklist`), 11 je odloženo s uvedeným důvodem
(`DEFERRED`), 5 podkladů se signálem `context` se neprochází a 7 zdrojů je
zakázaných nebo zavržených.

Všechny ostré běhy dosud proběhly jen nad testovací databází `h2regdocs_test`;
živá databáze `h2regdocs` ani její fronta kandidátů se nezměnily. První ostrý
běh nad živou databází patrně přinese zhruba 82 kandidátů z e-Sbírky (38 v pásmu
1), 1 z HYTEP a 44 návrhů předpisů (37 v pásmu 1), dohromady 127 kandidátů,
z toho 76 v pásmu 1; etapa E3 k nim přidá zhruba 102 kandidátů na normy
a technická pravidla (24 v pásmu 1), etapa E4 zhruba 10 (6 v pásmu 1), etapa E5
zhruba 6 (3 v pásmu 1) a etapa E6 zhruba 2 (oba v pásmu 1) — dohromady zhruba 247
kandidátů, z toho zhruba 111 v pásmu 1. Přesné počty budou záviset na stavu zdrojů
v den běhu.

Navrhujeme tento postup:

1. Sloučit větev do `master` (žádost o sloučení) a v hlavním stromu provést
   `git pull`; testovací web tím získá nové stránky fronty.
2. Pořídit zálohu živé databáze do `backups/`.
3. Založit alespoň dva editorské účty (`src/db/dbuser_add.py`), jinak kandidáty
   nikdo nepřijme.
4. Spustit spouštěč nanečisto nad živou databází a porovnat počty s odstavci
   8.7, 8.9 a 8.10:
   `harvest_sources.py --stage E1` a `harvest_sources.py --stage E2`.
5. Spustit týž příkaz s volbou `--apply`. První ostrý běh doplní do tabulky
   `DocumentCandidate` sloupce `signal`, `tier` a `occurrences`
   (`candidates.ensure_schema()`); kontroly platnosti zapíší změny stavu do
   `data/validity_cache.json`, jež do stavů dokumentů promítá
   `backfill_document_states.py --apply` jako dosud.
6. Pravidelně: zdroje s četností `weekly` (registry a návrhy) týdně, ostatní
   podle pole `cadence`; kontrolu dostupnosti (`check_sources.py --apply`)
   nejméně měsíčně.

Rozhodnutí, jež zůstávají otevřená: zapojení zdrojů IEC, EIGA a DVGW
(odstavec 8.7), přesunutí novel obecných předpisů do pásma 2 (odstavec 8.10),
registrace k REST API e-Sbírky a e-Legislativy (odstavec 8.15), žádost
o přístup k TRIS (odstavec 8.14) a plánovač (odstavec 4.5).

### 8.12 Etapa E3 (05.11.2026)

Etapa přinesla do fronty kandidátů normy a technická pravidla, výhradně jako
metadata (označení, název, vydání, vazby); chráněné plné texty nikdy.
Adaptéry jsou v modulu `src/tools/harvest_standards.py`:

| Zdroj | Adaptér | Co čte |
|---|---|---|
| `vestnik-unmz` | `vestnik_unmz` | Věstník ÚNMZ ve formátu PDF na předvídatelné adrese (`vestnik-<měsíc>-<rok>.pdf`), dvě poslední vydaná čísla: oznámení o vydání ČSN (vydané, změny, opravy, zrušené), evropské normy schválené k přímému používání jako ČSN, zahájené úkoly tvorby ČSN a návrhy evropských norem ve veřejném projednání. |
| `unmz-news` | `rss_items` | Kanál novinek ÚNMZ, jen položky se základním výrazem k vodíku. |
| `ec-harmonised-standards` | `harmonised_standards` | Souhrnné seznamy (XLSX) harmonizovaných norem Evropské komise pro směrnice PED, ATEX, plynová zařízení, MID a strojní zařízení; odkaz na soubor se čte ze stránky předpisu, protože jeho adresa se s každou aktualizací mění. |
| `cps-tpg` | `cps_tpg` | Katalog platných a neplatných technických pravidel TPG Českého plynárenského svazu. |
| `sae-standards` | `sae_crossref` | Normy SAE k vodíku z otevřeného API Crossref (prefix DOI 10.4271). |

Spouštěč odkládá zdroje `astm-d03` (web odmítá poctivě identifikovaného
robota), `asme-codes` (stránky norem jsou obchodem bez strojově čitelného
seznamu; nová vydání ASME B31.12 je vhodnější sledovat ručně) a `vestnik-unms-sr`
(rozcestník souborů PDF bez stálého vzoru názvů, priorita C).

**Klíče.** Norma má klíč `NORM:<označení>` v podobě, jakou čte
`citation_closure.own_keys()`: `ČSN EN 17124` i `EN 17124` mají klíč
`NORM:EN 17124`, takže převzatou normu databáze pozná bez ohledu na předponu
ČSN. Označení, jež `own_keys()` nečte (ČSN českého původu, TPG, SAE, ASME, ASTM
a další), mají klíč `NORM:` s úplným označením (`harvest.norm_key()`); podle téhož
pravidla databáze nově pozná i tyto své dokumenty. Návrh normy má klíč
`DRAFT-NORM:<označení>` (prEN, bez roku) nebo `DRAFT-NORM:CZ:<číslo úkolu>`
(zahájená ČSN). Revize normy SAE (písmena za číslem, například AMS2401A až L)
sdílejí jeden klíč.

**Pravidla.**

1. **Norma, jež je v databázi**, nevzniká jako kandidát, ale dostává změnu stavu
   do mezipaměti norem `data/norm_validity_cache.json`: nové vydání (stav
   „platná“ s datem vydání), změnu či opravu, nahrazení jinou normou (stav
   „nahrazená“, ze záznamu „K datu její účinnosti se zrušuje …“), zrušení
   (stav „zrušená“) a harmonizaci k předpisu (seznam předpisů s daty začátku
   a konce právního účinku). Jednu normu popisuje více zdrojů, záznamy se proto
   v mezipaměti slučují, nikoli přepisují. Do stavů dokumentů se tyto údaje zatím
   nepromítají, protože schéma stavy norem nerozlišuje (`doc/DATABASE_SCOPE.md`,
   odstavec 5).
2. **Norma, jež v databázi není**, je kandidátem v pásmu 1, obsahuje-li její
   název základní výraz k vodíku nebo nahrazuje-li normu databáze; v pásmu 2,
   obsahuje-li rozšiřující výraz (tlaková a plynová zařízení, hořlavý plyn,
   ochrana před výbuchem, nebezpečné věci, metrologie a další, odstavec 6); jiná
   norma kandidátem není.
3. **Návrh normy** (prEN, zahájený úkol tvorby ČSN) je kandidátem se signálem
   `draft` podle téhož pravidla; návrh revize normy databáze je v pásmu 1
   a nese identifikátory dokumentů, jež reviduje (`amends_ids`).
4. **Technická pravidla TPG** jsou kandidáty v pásmu 2 (věcně patří k plynovým
   zařízením), s vodíkem v názvu v pásmu 1; vedou se s typem „Norma“, protože
   databáze o nich podle `doc/DATABASE_SCOPE.md` (otázka O2) uchovává jen metadata.
5. **Normy SAE** řady J (silniční vozidla) jsou v pásmu 1, ostatní řady
   (letectví, materiály) v pásmu 2; normy, v nichž je vodík jen materiálovou
   vadou (vodíkové zkřehnutí, kadmiové pokovování), kandidáty nejsou.
6. **Kanál novinek ÚNMZ** propouští jen položky se základním výrazem k vodíku:
   rozšiřující výraz „metrologie“ by propustil většinu zpráv úřadu, jehož je
   metrologie agendou.

**Výsledek (05.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test`:

| Zdroj | Výsledek |
|---|---|
| Věstník ÚNMZ (č. 9 a 10/2026) | 20 kandidátů: 7 norem (2 v pásmu 1, mezi nimi ČSN EN ISO 19870-1 o emisích vodíkového řetězce) a 13 návrhů (11 v pásmu 1, mezi nimi kotle na plynná paliva pro 100 % vodík, moduly palivových článků prEN IEC 62282-2-400, revize ISO 12100 a norem pro výbušná prostředí); 14 nových vydání norem databáze (mj. ČSN EN 17124, ČSN EN 1555-1 až 3) |
| Novinky ÚNMZ | žádný nález |
| Harmonizované normy | 98 norem databáze s údaji o harmonizaci; žádná nová harmonizovaná norma nezmiňuje vodík |
| Katalog TPG | 69 kandidátů (3 v pásmu 1, mezi nimi TPG 304 03 „Plnicí stanice stlačeného vodíku pro mobilní zařízení“) |
| SAE (Crossref) | 13 kandidátů (8 v pásmu 1, mj. SAE J2601/4 a J2601/5, J2719/1, J3121, J3219) |

Celkem 102 kandidátů (24 v pásmu 1) a 107 záznamů v mezipaměti norem (14 nových vydání, 98 harmonizací; pět norem má obojí).

**Zjištění při provádění.**

1. **Věstník ÚNMZ nese víc, než registr uváděl**: vedle vydaných a zrušených ČSN
   i zahájené úkoly tvorby ČSN (oznámení „o zahájení zpracování návrhů“) a návrhy
   evropských norem ve veřejném projednání — včasný signál o normách v přípravě.
   Seznam úkolů je tabulkou, v níž se text názvu prolíná se sloupcem adres
   zpracovatelů; čte se proto jen levá část stránky, vymezená polohou záhlaví
   „Termíny“, a tabulka pokračuje na dalších stranách bez záhlaví. Obsah čísla
   uvádí názvy oznámení také, čtení proto začíná až na straně se záhlavím.
2. **Návrhy změn norem** se ve Věstníku uvádějí bez předpony prEN
   (`EN IEC 60079-11:2024/prA1:2026`); poznají se podle části `/pr…` v označení.
3. **„Hydrogenerators“** (synchronní hydroalternátory) začíná jako „hydrogen“;
   vyhledávací výrazy mají nově seznam výjimek (`harvest.NOT_TERMS`).
4. **Stránka jednoduchých tlakových nádob** nabízí souhrnný seznam jen jako PDF;
   adaptér ji přeskočí, chybou je teprve stav, kdy XLSX chybí u všech předpisů.
   Seznam plynových spotřebičů odkazuje na XLSX relativní adresou.
5. **Formulář kandidáta nenabízel typ „Norma“** (omezení na typy bez chráněného
   plného textu), takže normu nebylo možné přijmout. Omezení jsme zrušili:
   `fetch_fulltext.py` dokumenty typu „Norma“ nestahuje (požadavek R4.1), přijetí
   normy tedy plný text stahovat nezačne.
6. **TPG v databázi dosud nejsou žádné**; všech 69 platných pravidel je proto
   kandidáty.

**Otevřené body.**

1. **Stavy norem v databázi** — údaje mezipaměti norem (nové vydání, nahrazení,
   zrušení, harmonizace) promítnout do stavů dokumentů a do vazeb
   (nahrazená norma → nástupce, norma → směrnice), až schéma stavy norem
   rozliší (`doc/DATABASE_SCOPE.md`, odstavce 5 a 7).
2. **Návrh normy → vydaná norma** — návrh prEN či úkol ČSN by po vydání normy šlo
   propojit s ní (klíč návrhu nese převzaté označení).
3. **Odložené zdroje** — ASTM (403), ASME (ruční kontrola), Věstník ÚNMS SR.
4. **Katalog TPG v pásmu 2** — 66 pravidel bez vodíku v názvu; po prvních
   rozhodnutích editorů posoudit, zda je nezařadit hromadně.

### 8.13 Etapa E4 (05.11.2026)

Etapa zapojila kanály zpráv ministerstev, úřadů a agentur. Kanály čte společný
adaptér `harvest_standards.rss_items` (zavedený v etapě E3 pro novinky ÚNMZ),
zvláštní zdroje vlastní adaptéry v modulu `src/tools/harvest_feeds.py`:

| Zdroj | Adaptér | Výrazy |
|---|---|---|
| `acer`, `mpo-cz`, `eru-cz`, `mmr-stavebni-pravo`, `mzp-cz`, `cizp`, `coi`, `era-railways` | `rss_items` | jen základní výrazy (pásmo 1) |
| `suip`, `otif-rid` | `rss_items_broader` | základní (pásmo 1) i rozšiřující (pásmo 2) |
| `du-rid` | `rss_items_broader` a `du_rid_page` | základní i rozšiřující; změna stránky RID |
| `ehsp` | `ehsp_documents` | dokumenty z REST API WordPress |

**Proč jen u některých zdrojů rozšiřující výrazy.** Zprávy úřadů nejsou
dokumenty; z kanálu do fronty patří jen to, co se databáze patrně týká.
Rozšiřující výrazy (tlaková a plynová zařízení, nebezpečné věci a další,
odstavec 6) propouštíme jen tam, kde jsou samy agendou úřadu a zpráva o nich je
tedy signálem o změně pravidel: u OTIF a Drážního úřadu přeprava nebezpečných
věcí po železnici (RID), u SÚIP tlaková a plynová zařízení. U ostatních úřadů by
rozšiřující výraz propustil běžné zprávy jejich agendy, jako se to stalo
u novinek ÚNMZ s výrazem „metrologie“ (odstavec 8.12).

**Pravidla zvláštních adaptérů.**

1. **EHSP** — Knihovna médií webu `ehsp.eu` obsahuje vedle dokumentů i medailonky
   členů panelu („<jméno> Web“) a výzvy. Kandidátem je dokument, jehož název
   zmiňuje vodík (pásmo 1), nebo jde-li o odborný materiál podle názvu (zpráva,
   metodika, doporučení, statistika, RCS, HIAD, souhrnný list; pásmo 2).
   Medailonky a výzvy kandidáty nejsou. Dokumenty se vedou s typem „Metodika“.
2. **Stránka RID Drážního úřadu** — Změna stránky (pole `modified` v REST API
   WordPress) vznikne jako kandidát v pásmu 2 („Drážní úřad: změna stránky …“),
   aby editor ověřil, zda nepřináší nové znění RID nebo metodický pokyn. První
   ostrý běh nad danou databází jen zaznamená výchozí stav.

Kandidáti z kanálů nemají označení předpisu; databáze je pozná podle adresy
(`url:` v `harvest.known_keys()`).

**Výsledek (05.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test`: 10 kandidátů — 1 z ACER (pásmo 1), 8 dokumentů EHSP (5 v pásmu
1, mj. „Hydrogen Safety. Regulations, codes, and standards (RCS)“ a „EHSP Guidance
on Hydrogen Safety Engineering“ ve vydání 2026) a 1 z OTIF (pásmo 2: „Dangerous
goods by rail: final decisions for RID 2027“). Kanály MPO, ERÚ, MMR, MŽP, SÚIP,
ČIŽP, ČOI, ERA a Drážního úřadu v aktuálních oknech nic k vodíku nenesly; stránka
RID dostala výchozí stav.

**Zjištění při provádění.**

1. **Okna kanálů jsou krátká.** Kanál ČIŽP pokrývá zhruba 10 dní, MŽP, MMR a ACER
   dva týdny, ERÚ čtyři týdny, MPO (kanál energetiky) jen několik dní. Při
   měsíční četnosti, jež byla v registru, by se položky mezi běhy ztrácely;
   u těchto šesti zdrojů je četnost nově týdenní. Ostatní kanály (SÚIP, ČOI, ERA,
   Drážní úřad, OTIF) pokrývají měsíce.
2. **Kanál ACER je vadný**: prvek `<title>` obsahuje odkaz `<a href>`, prvek
   `<link>` týž odkaz zakódovaný jako adresu a datum je ve tvaru
   „Wed, 11/04/2026 - 07:38“. Čtení kanálů (`harvest_drafts.parse_rss`) bere
   nově název z celého textu prvku, adresu z odkazu a datum i v tomto tvaru.
3. **Kanál RSS ERÚ funguje** (dosud neověřená adresa z patičky webu); zdroj je
   nově ve stavu `ready`.
4. **Kanál OTIF** je jediný z etapy, jenž v prvním běhu přinesl změnu pravidel
   (RID 2027) — a to právě díky rozšiřujícím výrazům.

**Otevřené body.**

1. **Přínos kanálů** — po několika týdnech běhu vyhodnotit, kolik kandidátů
   z kanálů editoři přijali, a podle toho rozšiřující výrazy u dalších zdrojů
   zapnout, nebo kanály s nulovým přínosem převést na ruční kontrolu.
2. **Strategie MH SR** (`mhsr-vodikova-strategia`) — slovenská vodíková strategie
   je podkladem (`context`), sleduje se v rámci čtvrtletní ruční kontroly.

### 8.14 Etapa E5 (05.11.2026)

Etapa zapojila stránky bez kanálu a bez rozhraní, čtené jako HTML, a dohledání na
vyžádání. Pravidelné adaptéry jsou v modulu `src/tools/harvest_pages.py`, dohledání
v modulu `src/tools/harvest_lookups.py`:

| Zdroj | Adaptér | Co čte | Pravidlo |
|---|---|---|---|
| `ticr` | `ticr_news` | Aktuality Technické inspekce ČR — datované textové bloky jedné stránky | základní i rozšiřující výrazy (tlaková a plynová zařízení jsou agendou úřadu) |
| `hzs-cr` | `hzs_news` | Zpravodajství HZS ČR (převážně regionální zprávy) | jen základní výrazy |
| `cmi-oop` | `cmi_oop` | Seznam opatření obecné povahy ČMI (OOP k měřidlům) | vodík pásmo 1; výdejní stojany a měřidla plynu pásmo 2 (stojan na vodík by spadal pod takové opatření) |
| `md-adr` | `md_adr_pages` | Rozcestník ADR Ministerstva dopravy s datem aktualizace podstránek | změna data po posledním ostrém běhu → pásmo 2; první běh jen výchozí stav |
| `ec-have-your-say` | `hys_initiatives` | Iniciativy Komise pro „hydrogen“ přes rozhraní JSON, jež používá sám web | aktivní iniciativy dosud nepřijaté jako návrh (návrh sleduje OEIL a EUR-Lex) → návrh předpisu v pásmu 1 |

**Dohledání na vyžádání** spouští editor z příkazové řádky; výsledky se jen
vypíší, nic se nezapisuje:

```
.venv/bin/python src/tools/harvest_sources.py --lookup is-eia "vodík"
.venv/bin/python src/tools/harvest_sources.py --lookup sbirka-pp-usc "požární řád"
.venv/bin/python src/tools/harvest_sources.py --lookup echa-chem "hydrogen"
.venv/bin/python src/tools/harvest_sources.py --lookup data-europa-search "hydrogen refuelling"
.venv/bin/python src/tools/harvest_sources.py --lookup gesetze-im-internet "Wasserstoff"
```

| Zdroj | Dohledání | Ověřeno 05.11.2026 |
|---|---|---|
| `is-eia` | záměry v informačním systému EIA podle rychlého hledání (první strana výsledků) | „vodík“: 25 záměrů, mj. MSK2453 Výroba vodíku z obnovitelných zdrojů v Teplárně Krnov, ULK1291 ORLEN Unipetrol RPA |
| `sbirka-pp-usc` | předpisy krajů a obcí podle názvu, od nejnovějších | „požár“: požární řády obcí a poplachové plány krajů; „vodík“: 0 |
| `echa-chem` | látky v ECHA CHEM (nedokumentované rozhraní) | „hydrogen“: 20 látek |
| `data-europa-search` | datové sady katalogu data.europa.eu | „hydrogen refuelling“: plnicí stanice v Belgii a Německu |
| `gesetze-im-internet` | německé předpisy podle názvu (jen ke srovnání) | „Wasserstoff“: 3 předpisy, mj. zákon o urychlení vodíkové infrastruktury |

Dohledání v editorském rozhraní (například při posuzování kandidáta nebo záměru)
zatím zapojeno není; funkce jsou na to připraveny (`harvest_lookups.LOOKUPS`).

**Výsledek (05.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test`: 6 kandidátů — 3 iniciativy Have Your Say v pásmu 1 (nová
vodíková strategie, revize kritérií pro výrobu RFNBO, revize síťového kodexu
o přidělování kapacity v plynárenských přepravních soustavách), 1 aktualita TIČR
v pásmu 2 a 2 opatření ČMI v pásmu 2 (měřidla protečeného množství plynu,
převodníky hustoty plynů). HZS ČR v aktuálním zpravodajství vodík nezmiňuje;
rozcestník ADR dostal výchozí stav.

**Zjištění při provádění.**

1. **TRIS uzavřel vyhledávání robotům.** První dotaz POST na `/en/search/results`
   prošel (52 oznámení pro „hydrogen“), další server odmítl s HTTP 403
   „Disallowed by robots.txt“. `robots.txt` zakazuje kořenové `/search/`;
   provozovatel tím vyhledávání pro roboty vylučuje i v jazykové cestě. Zdroj je
   nově ve stavu `prohibited` a nesleduje se; náhradou je e-mailová konference
   TRIS nebo ruční kontrola. Adaptér (`tris_notifications`) zůstává připraven pro
   případ, že by provozovatel přístup povolil.
2. **Have Your Say má rozhraní JSON** (`brpapi/searchInitiatives`), jež ověření
   v říjnu nenašlo; zdroj je nově ve stavu `ready`. Rozhraní nese fázi iniciativy,
   což umožňuje vynechat iniciativy, jež už jsou návrhem Komise.
3. **Aktuality TIČR** jsou bloky oddělené nezalomitelnými mezerami; datum uvnitř
   textu zprávy („ze dne 13.02.2026“) blok nezačíná.
4. **IS EIA** vyžaduje relaci a všechna pole formuláře; bez nich vrací jen
   formulář.
5. **HZS ČR** je web Next.js, články jsou však v odkazech serverem vykreslené
   stránky; zpravodajství je převážně regionální.

**Otevřené body.**

1. **Dohledání v editorském rozhraní** — nabídnout `--lookup` přímo u kandidáta
   (například IS EIA a Sbírku ÚSC při posuzování konkrétního místa).
2. **TRIS** — požádat provozovatele o přístup, nebo se přihlásit do e-mailové
   konference.
3. **Podklady DG ENER a European Hydrogen Observatory** (`context`) — sledovat
   v rámci čtvrtletní ruční kontroly.

### 8.15 Etapa E6 (05.11.2026) a dokončení plánu

Etapa se týkala zdrojů, jež v plánu čekaly na správní krok nebo na rozhodnutí.
Kontrola dostupnosti 05.11.2026 potvrdila stav z října: UNECE (oba zdroje),
veřejný registr Rady EU a BAuA vracejí poctivě identifikovanému robotu HTTP 403
(ochrana proti robotům), ostatní odpovídají obalem aplikace vykreslované
v prohlížeči.

**Aplikace Komise.** Rejstřík komitologie, rejstřík aktů v přenesené pravomoci
a registr dokumentů Komise za ochranou proti robotům nejsou a `robots.txt` jejich
cesty nezakazuje. Každou aplikaci jsme jednou načetli v headless prohlížeči
a zaznamenali, jaká rozhraní JSON si sama volá; adaptéry v modulu
`src/tools/harvest_eu_registers.py` volají tatáž rozhraní stejným způsobem jako
aplikace, bez prohlížeče:

| Zdroj | Adaptér | Rozhraní a pravidlo |
|---|---|---|
| `ec-comitology-register` | `comitology_documents` | POST `core/api/front/documents/search` řazený podle data vzniku; 500 nejnovějších dokumentů (asi čtyři týdny, proto týdně); dokument, jehož název nebo výbor zmiňuje vodík a jenž není mezi vzory chemických nálezů EUR-Lexu (biocidy s peroxidem vodíku). Návrh prováděcího aktu je návrhem v pásmu 1, jiný dokument (pořad jednání, hlasování) kandidátem v pásmu 2. |
| `ec-regdel` | `delegated_acts` | POST `web/delegatedActs` s relací a tokenem CSRF, jež aplikace získává z `web/security/status`; hledání „hydrogen“, „RFNBO“ a „non-biological origin“; akt, jenž dosud není vyhlášen, je návrhem v pásmu 1. |
| `ec-documents-register` | `commission_documents` | POST `api/groupSearch`; dokumenty COM (návrhy) a C za posledních 90 dní s vodíkem v názvu, v pásmu 2, protože návrhy i akty sleduje také EUR-Lex a Legislative Observatory. Hledání jen v názvu rozhraní odmítá, filtruje proto adaptér. |

**Zdroje za ochranou proti robotům.** UNECE (předpisy pro vozidla i nebezpečné
věci), veřejný registr Rady EU a BAuA jsme převedli do stavu `manual_only`;
kontrolují se v rámci čtvrtletní ruční kontroly (`harvest_sources.py
--checklist`). Ochranu neobcházíme. Část jejich signálu nesou jiné zdroje: RID
kanál OTIF, ADR rozcestník Ministerstva dopravy; ADN a předpisy EHK OSN pro
vozidla zůstávají jen ruční.

**e-Legislativa.** Oficiální REST API vyžaduje klíč, jejž přiděluje Ministerstvo
vnitra po registraci; registrace je společná s REST API e-Sbírky. Podání učiní
člen týmu formulářem do datové schránky ministerstva (ID 6bnaawp, předmět
„e-Sbírka a e-Legislativa – registrace REST API“) s odhadem objemu dotazů;
posouzení trvá až deset pracovních dní. Portál e-Legislativy sám volá
nedokumentované rozhraní, jež odpovídá i bez klíče; nepoužíváme je, protože
oficiální cesta s registrací existuje. Zdroj spouštěč do registrace odkládá.

**NANDO** (oznámené subjekty) zůstává zdrojem k dohledání ve webovém rozhraní;
pro databázi má nízkou prioritu.

**Výsledek (05.11.2026).** Suchý běh nad živou databází a ostrý běh nad
`h2regdocs_test`: 2 kandidáti v pásmu 1 — návrh nařízení Komise, jímž se mění
příloha XVII nařízení REACH (rejstřík komitologie; dva odklady schválení biocidů
s peroxidem vodíku vzory vyřadily), a dosud nevyhlášená směrnice Komise
v přenesené pravomoci o intenzitě emisí skleníkových plynů v životním cyklu
(rejstřík aktů v přenesené pravomoci, nalezena dotazem „non-biological origin“).
Registr dokumentů Komise za 90 dní žádný dokument COM ani C s vodíkem v názvu
neobsahoval.

**Stav registru po dokončení plánu.** Zdroje, jež čte spouštěč, mají nově stav
`automated` a v poli `screener` adaptéry; ostatní stavy odpovídají tomu, jak se
zdroj sleduje (odstavec 2 a souhrn v odstavci 8.11).

**Otevřené body po dokončení plánu.**

1. **První ostrý běh nad živou databází** podle odstavce 8.11 (záloha,
   editorské účty, suchý běh, `--apply`).
2. **Plánovač** pravidelných běhů (odstavec 4.5).
3. **Registrace k REST API** e-Sbírky a e-Legislativy (výše).
4. **Rozhodnutí o zdrojích, jejichž stávající skripty obcházejí ochranu proti
   robotům** (IEC, EIGA, DVGW; odstavec 8.7), a žádost o přístup k TRIS
   (odstavec 8.14).
5. **Vyhodnocení po několika týdnech provozu**: pásma a vzory podle rozhodnutí
   editorů (odstavce 8.9, 8.10, 8.13), přínos kanálů úřadů.
6. **Navazující úpravy databáze**: stavy norem a jejich vazby (odstavec 8.12),
   propojení návrhu předpisu s vyhlášeným předpisem (odstavce 8.10 a 8.12),
   dohledání v editorském rozhraní (odstavec 8.14).


### 8.16 Zkouška nanečisto na vývojové instalaci a prohlížečový test (05.11.2026)

Řetěz *zdroj → nález → fronta kandidátů → dva editoři → dokument* jsme ověřili
na vlastní vývojové instalaci dvakrát: trvalým prohlížečovým testem bez sítě
a jednorázovou zkouškou prvního ostrého běhu nad testovací databází. Živá
databáze `h2regdocs` zůstala nedotčena.

**Prohlížečový test** `tests/e2e/test_harvest_queue.py` (spouští jej
`run_tests.py` spolu s ostatními scénáři; Flask v ladicím režimu na portu 5001
nad `h2regdocs_test`, Chromium bez okna přes Playwright). Nálezy nejsou
staženy, ale zaznamenány: zapisuje je `harvest.write_findings()` stejně jako
běh s `--apply`. Pokrývají návrh zákona nalezený Sněmovnou i Senátem (jeden
kandidát, dva nálezy, novela dokumentu databáze), normu v pásmu 2, vyhlášku
s připojenou novelou, vyřazený nález a nález dokumentu, který databáze už má.
Scénář prochází filtry fronty (pásmo, zdroj, skupina — návrhy `DRAFT-CZ:` patří
k českým předpisům), detail s nálezy a s dokumentem, jejž návrh mění, návrh
přijetí editorem A a potvrzení editorem B; pak ověří, že vznikl dokument ve
stavu „připravovaný“ s vazbou „novelizuje“ (AMENDS). Fixtury (dva editoři,
tři kandidáti, vzniklý dokument a jeho vazby) po sobě maže. Snímky
`HarvestQueueTestCase-01…06` ukládá do `data/test_screenshots/<relace>/`.

**Zkouška prvního ostrého běhu.** Postup podle odstavce 8.11 nad čerstvou kopií
živé databáze (`run_tests.py` s obnovou testovací databáze):

1. `harvest_sources.py --stage E1 … E6 --apply --env-file .env.test` —
   všechny etapy za sebou trvaly 18 minut, z toho 13 minut etapa E1 (stav 397
   norem STN a 39 ČSN); žádný adaptér neskončil chybou.
2. Dva editorské účty v testovací databázi skriptem
   `src/db/dbuser_add.py … --apply --env-file .env.test` (heslo skript čte ze
   standardního vstupu, není-li terminál).
3. Ladicí server z pracovního stromu na portu 5001 a projití fronty
   v prohlížeči bez okna (snímky v `data/test_screenshots/rehearsal_20261105/`).

| Zdroj | Nových kandidátů | Z toho pásmo 1 |
|---|---|---|
| e-Sbírka (nové předpisy a novely) | 82 | 38 |
| Poslanecká sněmovna (+ Senát: 4 nálezy ke stejným tiskům) | 34 | 28 |
| ČSN / TPG (ČPS) | 69 | 3 |
| Věstník ÚNMZ | 20 | 13 |
| SAE | 13 | 8 |
| Legislativní observatoř EP | 9 | 9 |
| EHSP | 8 | 5 |
| ostatní (HYTEP, VeKLEP, ACER, OTIF, HYS, TIČR, ČMI, komitologie, akty v přenesené pravomoci) | 12 | 7 |
| **celkem** | **247** | **111** |

Počty se přesně shodují s odhadem v odstavci 8.11. Ve frontě je spolu
s kandidáty z citací a z kontroly platnosti 543 otevřených kandidátů (405
v pásmu 1, 138 v pásmu 2); 4 kandidáty našly dva zdroje, 48 kandidátů mění
dokument, který databáze už obsahuje. Opakovaný běh týchž zdrojů nepřidal nic
nového, jen nálezy aktualizoval (`updated`), takže ostrý běh lze bezpečně
opakovat. Stránky fronty a detailů neměly chybu JavaScriptu ani chybovou
odpověď serveru.

**Vada nalezená zkouškou a opravená.** 63 kandidátů ze zdrojů (všechny sněmovní
tisky, novely z e-Sbírky, procedury EP, návrhy Komise) nemělo typ dokumentu
a formulář návrhu přijetí v takovém případě předvybral první typ v seznamu,
„Metodika“ — editor, který by si toho nevšiml, by přijal vyhlášku jako
metodiku. Oprava:

* formulář nabízí u kandidáta bez typu volbu „— vyberte —“ a návrh bez zvoleného
  typu odmítne (`_candidate_fields.html`, kontrola v `read_metadata` už byla);
* `harvest.guess_document_type()` odvodí typ návrhu předpisu a novely z názvu
  (české názvy podle začátku: „Vládní/Senátní návrh zákona“, „Návrh poslanců …
  na vydání zákona“, „Zákon, kterým…“, „Vyhláška“, „Nařízení vlády“; názvy EU
  podle prvního výskytu „nařízení/regulation“, „směrnice/directive“,
  „rozhodnutí/decision“). Zprávy a aktuality se netypují — „Vláda schválila
  zákon…“ není zákon;
* `candidates.upsert_finding()` doplní chybějící typ i kandidátovi, který už ve
  frontě je; typ, který zadal editor nebo zdroj, nepřepisuje.

Po opravě zůstalo bez typu 9 kandidátů (3 iniciativy Komise, 3 procedury EP bez
druhu aktu v názvu, 3 zprávy); typ u nich volí editor.

**Pro první ostrý běh nad živou databází** z toho plyne: krok 4 a 5 odstavce
8.11 provést pro všechny etapy E1–E6 (počítat zhruba s 20 minutami); záznam
běhů `data/source_checks.jsonl` rozlišuje databázi, takže běhy nad testovací
databází navazování živých běhů neovlivní a první živý běh začne od začátku.
Testovací databázi lze pro další zkoušku obnovit příkazem
`run_tests.py` (bez `--no-refresh`); zkouška se tím smaže.

**Doplněno 05.11.2026 (fronta kandidátů po prohlídce editorem).** Návrh přijetí
nese jeden nebo více věcných okruhů (sloupec `scope_areas`); kandidát z citací
ukazuje kontext citace v každém citujícím dokumentu (až tři místa, přibližně 300
znaků před citací a 400 po ní, označení vyznačeno). Před nasazením na živou
databázi je proto třeba doplnit schéma (`candidates.ensure_schema()`, jež volá
`import_candidates.py --apply` i `harvest_sources.py --apply`) a kontexty
otevřených kandidátů obnovit během `import_candidates.py --apply`.

### 8.17 První ostrý běh nad živou databází a plánovač (19.11.2026)

Ministerstvo průmyslu a obchodu se v připomínkách k výsledku V01 ptá, jak se
zajistí aktuálnost databáze a kde jsou připravované předpisy
(`doc/MPO_PRIPOMINKY.md`, odstavec 4.4). Odpovědí je pravidelný běh spouštěče
nad živou databází, fronta kandidátů s rozhodováním dvou editorů, převod
připravovaného dokumentu na vyhlášený předpis a u každého dokumentu viditelné
datum poslední kontroly jeho stavu. Tento odstavec popisuje, co k tomu přibylo,
přesný postup prvního ostrého běhu a návrh plánovače.

**Převod návrhu na vyhlášený předpis.** Stránka *Připravované dokumenty*
(`/admin/drafts`, `app/drafts_admin.py`; odkaz je v záhlaví revizí dokumentů
a u připravovaného dokumentu na jeho stránce, je-li editor přihlášen) vypisuje
dokumenty, jejichž aktuální verze je ve stavu „připravovaný“ (v živé databázi
151, převážně návrhy norem). Editor u návrhu zvolí, jak skončil:

* *dokument se stal vyhlášeným předpisem* — dokument zůstane týž, dostane stav
  „vyhlášený, dosud neúčinný“ nebo „účinný“ a případně nové označení (číslo ve
  Sbírce, EN místo prEN), název, adresu a datum účinnosti;
* *vyhlášený předpis je v databázi jako jiný dokument* — editor uvede jeho
  označení; návrh se k němu připojí vazbou „návrh vyhlášen jako“ (`ENACTED_AS`),
  sám bude veden jako „nahrazený“ a vyhlášený předpis dostane zvolený stav
  (zrušený předpis se nemění).

Změnu, stejně jako opravu záznamu nebo přijetí kandidáta, navrhuje jeden editor
a potvrzuje jiný (tabulka `DocumentStateChange`, kontrola
`chk_dsc_distinct_reviewers`); navrhovatel může návrh stáhnout. Potvrzení
zapíše živou databázi ihned, každý krok jde do auditního záznamu a změna se
uloží i do `data/manual_corrections.json` (stav `stav_dokumentu`) a do
`data/document_relations_editor.json`, aby ji přestavba databáze zachovala.
Kontrola platnosti (`backfill_document_states.py`) stav potvrzený editorem
změní jen tehdy, zjistí-li zrušení nebo jiný stav; pouhá absence záznamu v její
mezipaměti jej nevrací. Návrh bez označení i adresy změnu přestavbou nepřenese;
stránka na to editora upozorní.

**Datum poslední kontroly.** Stránka dokumentu uvádí v metadatech „Poslední
kontrola stavu“ s datem a zdrojem (např. „27.10.2026 (e-Sbírka)“, „05.11.2026
(ČSN online)“, „19.11.2026 (editor Jan Novák)“), u dokumentu bez kontroly
„dosud neověřeno“. Údaj je uložen ve sloupcích `Document.status_checked_at`
a `status_checked_by` (`src/tools/status_checks.py`): vychází z mezipamětí
kontrol `data/validity_cache.json` (předpisy, e-Sbírka a Cellar)
a `data/norm_validity_cache.json` (normy, ČSN online, Normoff, Věstník ÚNMZ,
seznamy harmonizovaných norem), do nichž spouštěč zapisuje výsledek každé
kontroly i tehdy, když se stav nezměnil. Za kontrolu nepovažujeme záznam bez
výsledku („nezjištěno“, samotný výskyt v seznamu harmonizovaných norem).
`data/source_checks.jsonl` se pro tento údaj nečte: zaznamenává běhy zdrojů,
nikoli jednotlivé dokumenty. Toto řešení jsme zvolili jako nejjednodušší
spolehlivé — údaj se zapisuje v témže kroku, v němž se z mezipamětí promítají
stavy dokumentů, a datum se nikdy neposouvá zpět. Nanečisto nad živou
databází (19.11.2026): datum dostane 226 dokumentů (Cellar 167, e-Sbírka 37,
Věstník ÚNMZ 13, seznamy harmonizovaných norem 7, ČSN online 1, Normoff 1);
ostatní zůstanou „dosud neověřeno“, mezi nimi 395 norem, u nichž Normoff stav
nezjistil.

**Stav živé databáze (čteno 19.11.2026).** 1486 dokumentů (1300 účinných,
151 připravovaných, 35 zrušených), ve frontě 296 kandidátů z citací a kontroly
platnosti (295 nových, 1 navržený), dva aktivní editorské účty (`prikryl`,
`vahalik`). Tabulka `DocumentCandidate` dosud nemá sloupce `signal`, `tier`,
`occurrences` a `scope_areas`, chybí tabulka `DocumentStateChange`, typ vazby
`ENACTED_AS` a sloupce `status_checked_*`.

**Odhad prvního běhu nanečisto nad živou databází (19.11.2026).** Všechny
adaptéry spouštěče jsme spustili tak jako při prvním běhu (bez data posledního
běhu) a nálezy porovnali s dokumenty i s frontou živé databáze, aniž by se
cokoli zapsalo (spojení jen pro čtení, bez záznamu do `data/source_checks.jsonl`):
**252 nových kandidátů, z toho 112 v pásmu 1** a 140 v pásmu 2; 8 nálezů
e-Sbírky se týká kandidátů, kteří už ve frontě jsou (jen se doplní jejich
doklady), 18 dokumentů HYTEP databáze už má. Kontroly stavu norem vrátily 112
nálezů (13 platných norem z Věstníku ÚNMZ, 99 záznamů seznamů harmonizovaných
norem); kontroly platnosti předpisů a stav ČSN/STN nic neprověřovaly, protože
jejich mezipaměti jsou mladší než 30 dní. Proběhne-li ostrý běh po 26.11.2026,
kontrola platnosti předpisů (záznamy z 27.10.2026) je prověří znovu a běh se
o tuto dobu prodlouží. Žádný adaptér neskončil chybou.

| Zdroj | Nových kandidátů | Z toho pásmo 1 |
|---|---|---|
| e-Sbírka (nové předpisy a novely; 49 nálezů vyřazeno filtrem) | 82 | 38 |
| ČSN / TPG (ČPS) | 69 | 3 |
| Poslanecká sněmovna (+ Senát: 1 nález k témuž tisku) | 35 | 28 |
| Věstník ÚNMZ | 23 | 14 |
| SAE | 13 | 8 |
| Legislativní observatoř EP | 9 | 9 |
| EHSP | 9 | 5 |
| ostatní (HYTEP, VeKLEP, ACER, OTIF, Have Your Say, TIČR, ČMI, akty v přenesené pravomoci) | 12 | 7 |
| **celkem** | **252** | **112** |

Odhad se od zkoušky z 05.11.2026 (odstavec 8.16; 247 a 111) liší jen
nepatrně; přesné počty budou záviset na stavu zdrojů v den běhu.

**Postup prvního ostrého běhu.** Příkazy se spouštějí v hlavním stromu
`/home/laborator/DEVEL/nahyc-h2db` interpretem `.venv/bin/python` (zkráceně
`py`); všechny pracují s databází z `.env`, tedy se živou `h2regdocs`.

1. **Sloučení a nasazení.** Po přijetí žádosti o sloučení větve do `master`
   provést v hlavním stromu `git pull`. Tím se nový kód projeví na testovacím
   webu; stránky fronty kandidátů budou až do kroku 3 hlásit chybu (chybějící
   sloupce), kroky 2 a 3 je proto vhodné provést ihned po něm.
2. **Záloha.** `py src/tools/backup_db.py --reason before_first_harvest`
   (vytvoří `backups/h2regdocs_<datum_čas>_before_first_harvest.sql.gz`).
3. **Schéma.**
   * `py src/tools/import_candidates.py --apply` — doplní sloupce tabulky
     `DocumentCandidate` (`candidates.ensure_schema()`) a obnoví doklady
     a kontexty citací otevřených kandidátů (stahuje názvy z Cellaru
     a zakonyprolidi.cz, trvá několik minut);
   * `py src/tools/backfill_document_states.py` nanečisto (očekáváme 0 změn
     stavu, 0 vazeb `REPEALS` a 226 dat poslední kontroly), potom
     `py src/tools/backfill_document_states.py --apply` — založí tabulku
     `DocumentStateChange`, typ vazby `ENACTED_AS` a sloupce `status_checked_*`
     a zapíše data poslední kontroly.
4. **Editorské účty.** V živé databázi jsou dva aktivní účty (`prikryl`,
   `vahalik`), což pravidlu dvou editorů postačuje; ověřit, že se oba přihlásí
   na `/admin/login`. Další účet lze založit příkazem
   `py src/db/dbuser_add.py <login> "<jméno>" <e-mail> --apply` (heslo se
   zadává interaktivně).
5. **Běh nanečisto.** `for s in E1 E2 E3 E4 E5 E6; do py src/tools/harvest_sources.py --stage $s; done`
   a porovnat počty s tabulkou výše (běh nanečisto zapíše do
   `data/source_checks.jsonl` jen záznamy označené `"applied": false`).
6. **Ostrý běh.** `for s in E1 E2 E3 E4 E5 E6; do py src/tools/harvest_sources.py --stage $s --apply; done`
   (zhruba 20 minut). Nálezy se zapíší do fronty kandidátů; veřejné stránky se
   nezmění, dokument vznikne teprve po rozhodnutí dvou editorů. Změny stavu
   norem se zapíší do `data/norm_validity_cache.json`, předpisů do
   `data/validity_cache.json`.
7. **Stavy a data kontrol.** `py src/tools/backfill_document_states.py --apply`.
8. **Kontrola.** Na `/admin/candidates` ověřit počty (filtr „oba vztahy“);
   na stránce některého dokumentu údaj „Poslední kontrola stavu“.
9. **Datové soubory.** Běh změní v hlavním stromu soubory pod správou verzí
   (`data/source_checks.jsonl`, `data/norm_validity_cache.json`,
   `data/harvest_not_imported.json`, případně `data/validity_cache.json`
   a `data/accepted_candidates.json`). Je třeba je zapsat do repozitáře, jinak
   příští `git pull` (nasazení) narazí na místní změny (otevřená otázka 3 níže).

**Návrh plánovače.** Konfigurace je v adresáři `deploy/scheduler/`
a **není nainstalována**. Každý plánovaný běh volá skript
`src/tools/scheduled_harvest.sh <četnost>`: zálohu databáze, běh zdrojů dané
četnosti s `--apply`, nakonec `backfill_document_states.py --apply`; běhy se
nepřekrývají (zámek `.harvest.lock`), záznam jde do `logs/harvest_RRRRMM.log`
a volbou `--dry-run` lze skript zkusit bez zápisu. Četnosti odpovídají
`doc/DATABASE_SCOPE.md`, odstavci 6, a poli `cadence` registru:

| Běh | Kdy | Zdroje |
|---|---|---|
| `weekly` | v pondělí 3:30 | 14 zdrojů: EUR-Lex (Cellar), e-Sbírka, VeKLEP, sněmovní a senátní tisky, Legislativní observatoř EP, rejstřík komitologie, akty v přenesené pravomoci, ACER, MPO, ERÚ, MMR, MŽP, ČIŽP |
| `monthly` | 2. den v měsíci 4:30 | 14 zdrojů (Věstník ÚNMZ, aktuality ÚNMZ, harmonizované normy, ČPS/TPG, Have Your Say, rejstřík dokumentů Komise, TIČR, HZS, SÚIP, ČMI, ČOI, ERA, MD ADR, Drážní úřad), navíc stav ČSN a STN (`csn-online`, `normoff-stn`, v registru „na vyžádání“; katalogy norem jsou podle odstavce 6 měsíční) a kontrola dostupnosti všech zdrojů (`check_sources.py --apply`) |
| `quarterly` | 3. ledna, dubna, července a října 5:30 | 4 zdroje: SAE, HYTEP, EHSP, OTIF |

Soubory: `h2db-harvest@.service` (služba systemd, instance = četnost, uživatel
`laborator`), `h2db-harvest-weekly.timer`, `h2db-harvest-monthly.timer`,
`h2db-harvest-quarterly.timer` (s `Persistent=true`, takže běh zmeškaný při
vypnutém serveru proběhne po startu) a `h2db-harvest.crontab` jako varianta bez
systemd. Postup instalace uvádí `deploy/scheduler/0README.md`. Ruční kontroly
(`harvest_sources.py --checklist`, 16 zdrojů) a měření úplnosti plánovač
nespouští; připomenutí čtvrtletní ruční kontroly zůstává na garantovi.

**Ověření.** Testy `test_status_checks.py`, `test_state_changes.py`,
`test_backup_db.py`, integrační `test_drafts_admin.py` (testovací databáze)
a prohlížečový scénář `tests/e2e/test_drafts.py`; skript plánovače jsme spustili
nanečisto (`scheduled_harvest.sh weekly --dry-run`) nad živou databází,
zálohu (`backup_db.py`) nad testovací databází.

**Otevřené otázky pro zadavatele a garanta.**

1. **Plánovač (R1.9).** Zda plánovač zavést, na kterém serveru (testovací web
   běží na `nahyc.fd.cvut.cz`, server `nahyc.fel.zcu.cz` je mimo náš dosah)
   a zda časovač systemd, nebo crontab.
2. **Kdo frontu posuzuje a jak často.** Pro garanta je třeba sepsat krátký
   provozní dokument (`doc/MPO_PRIPOMINKY.md`, odstavec 4.4): kdo kandidáty
   a připravované dokumenty posuzuje, v jakém intervalu a podle jakých zdrojů.
3. **Datové soubory provozu.** Běhy na serveru mění soubory pod správou verzí
   v hlavním stromu, z něhož běží web. Možnosti: pravidelně je zapisovat do
   repozitáře, nebo je přesunout mimo správu verzí (adresář provozních dat).
4. **Registrace k REST API e-Sbírky a e-Legislativy** (odstavec 8.15) a **žádost
   o přístup k TRIS** (odstavec 8.14).
5. **Zdroje IEC, EIGA a DVGW** (odstavec 8.7) — zda je zapojit, když stávající
   skripty obcházejí ochranu proti robotům.
6. **Četnost kontroly stavu ČSN a STN** — v registru „na vyžádání“, návrh
   plánovače je spouští měsíčně; je-li to pro zdroje příliš časté, stačí je
   z měsíčního běhu vypustit.
