# Vypořádání připomínek Ministerstva průmyslu a obchodu k výsledku V01

> Historie dokumentu:  
> 2026-11-30 jprk Zkrácená verze k odeslání (stav k 28.11.2026); podrobné vypořádání je v doc/MPO_VYPORADANI_PODROBNE.md

Dokument shrnuje vypořádání připomínek, jež MPO vzneslo k výsledku V01 „Databáze regulačních předpisů a předrealizačních procesů“ dílčího projektu DP004. Ke každé připomínce uvádíme její znění, příčinu nedostatku, opatření, jež jsme již provedli, a opatření, která ještě provedeme, včetně předpokládaného termínu. V odstavci 4 odpovídáme na otázky, které MPO položilo nebo jež z připomínek vyplývají, v odstavci 5 uvádíme další nedostatky, jež jsme při rozboru nalezli sami, a v odstavci 6 harmonogram dalšího postupu. Dokument končí otevřenými otázkami k jednání (odstavec 7) a přílohou A se seznamem strategických dokumentů z rešerše, které jsme do databáze doplnili.

Stav databáze a webové aplikace uvádíme k 28.11.2026. Provozní verze aplikace běží na adrese <https://nahyc.fel.zcu.cz/h2db/>. Úpravy popsané v tomto dokumentu jsme vyvíjeli a ověřovali na testovací verzi (<https://nahyc.fd.cvut.cz/h2db/>). Ta může být nestabilní a její data se do provozní verze nepromítají.

Dokument je záměrně stručný. Podrobné vypořádání s rozborem každé připomínky, provozní dokument „Provoz a udržování aktuálnosti databáze“ a záznam ověření webové aplikace rádi dodáme na vyžádání.

## 1. Podklady

Vypořádáváme připomínky ze dvou e-mailů:

1. **E-mail ze 17.04.2026** — šest konkrétních výhrad doložených snímky obrazovky a celkové hodnocení, že výsledek „v této podobě“ nelze schválit.
2. **E-mail z 22.05.2026** — dvě tabulky předpisů, které by podle MPO měly být v databázi (česká legislativa a evropská a mezinárodní legislativa zpracovaná Centrem dopravního výzkumu), návrh kategorie „Strategie“ a dotaz, jak bude zajištěna aktuálnost předpisů.

Vypořádání předkládáme se zpožděním několika měsíců, za něž se omlouváme. Připomínky považujeme za oprávněné. Jejich společnou příčinou je, že databáze vznikla sloučením tří samostatných rešerší, jež se lišily rozsahem i způsobem zápisu, a že jsme výsledek předali bez soustavné kontroly obsahu z pohledu uživatele a bez nezávislého měření úplnosti. Nestačilo proto opravit jednotlivé záznamy: databázi i aplikaci jsme z velké části přestavěli a zavedli průběžnou údržbu.

## 2. Přehled stavu připomínek

| # | Připomínka | Stav k 28.11.2026 | Zbývá |
|---|---|---|---|
| 1 | Dokument se zobrazí dvakrát česky a dvakrát anglicky. | Vyřešeno: duplicity odstraněny, jazykové verze v jednom řádku. | Vysvětlit jazykové verze na webu (do 11.12.2026). |
| 2 | Dotaz „RFNBO“ vrací čtyřikrát týž dokument. | Vyřešeno: dotaz vrací 19 dokumentů, každý jednou. | — |
| 3 | Chybějí akty v přenesené pravomoci. | Vyřešeno: samostatný filtr, chybějící akty doplněny. | — |
| 4 | Současně „MD“ i „Ministerstvo dopravy“. | Vyřešeno. | — |
| 5 | MPO odpovědné za zákon o dráhách. | Vyřešeno, opraveny i další instituce. | — |
| 6 | Zastaralá hláška u energetického zákona. | Vyřešeno; popisy předpisů převzaty z jejich textu. | Popisy norem (průběžně). |
| 7 | Chybějí připravované předpisy. | Sběr návrhů předpisů v provozu. | Posouzení nálezů (do 18.12.2026). |
| 8 | Chybějí existující předpisy (tabulky MPO a CDV). | Vyřešeno: 82 z 90 řádků je v databázi, 8 neoznačuje dokumenty. | — |
| 9 | Nová kategorie „Strategie“. | Vyřešeno: 32 dokumentů. | — |
| 10 | Jak bude zajištěna aktuálnost. | Automatické kontroly v provozu od 28.11.2026. | — |

## 3. Vypořádání jednotlivých připomínek

### 3.1 Opakované zobrazení dokumentu v obou jazycích

**Znění:** „Proč, když je dokument vybrán podle nějakého kritéria, tak se zobrazí několikrát … 2× česky a 2× anglicky.“ Příkladem bylo rozhodnutí ECB (EU) 2018/546.

**Příčina:** Týž předpis byl ve více rešerších, které jej zapsaly různě, takže je slučování nerozpoznalo. Česká a anglická verze byly navíc dvěma řádky výsledků. Rozhodnutí ECB se vodíku netýká.

**Co jsme udělali:** Duplicity jsme sloučili a rozhodnutí ECB vyřadili. Každý předpis je ve výsledcích jedním řádkem se štítky jazykových verzí CS a EN; počty dokumentů počítají předpisy, nikoli jazykové verze.

**Co ještě uděláme:** Na webu vysvětlíme, u kterých dokumentů a proč vedeme anglickou verzi (do 11.12.2026).

### 3.2 Opakovaný výsledek dotazu „RFNBO“

**Znění:** „Proč, když zadám RFNBO, se mi objeví 4× stejný dokument …“

**Příčina:** Směrnice RED III byla v databázi několikrát (viz 3.1) a vyhledávání neznalo zkratky, takže nenašlo ani akty v přenesené pravomoci (EU) 2023/1184 a 2023/1185, jež pojem RFNBO vymezují.

**Co jsme udělali:** Duplicity jsme odstranili. Vyhledávání prochází i označení a klíčová slova dokumentů a používá slovník zkratek (RFNBO, AFIR, RED II, RED III, LEX OZE a další). Pokrytí tématu RFNBO jsme porovnali s referenčním seznamem a osm chybějících aktů doplnili, mimo jiné čtyři prováděcí rozhodnutí o certifikačních režimech RFNBO. Dotaz „RFNBO“ nyní vrací 19 dokumentů, každý jednou.

**Co ještě uděláme:** Slovník budeme rozšiřovat podle dotazů uživatelů, například o „LEX vodík“.

### 3.3 Akty v přenesené pravomoci

**Znění:** „Proč tam nejsou delegované akty, přestože to jsou jedny z nejdůležitějších dokumentů pro vodíkové technologie?“

**Příčina:** Databáze akty v přenesené pravomoci obsahovala, ale nešlo je jako takové najít. Některé, například nařízení (EU) 2025/2359 o metodice pro nízkouhlíkový vodík, skutečně chyběly.

**Co jsme udělali:** Akty EU nesou podtyp a katalog má filtry „Akt v přenesené pravomoci (EU)“ (6 nařízení) a „Prováděcí akt (EU)“ (15 předpisů). Chybějící akty, mezi nimi (EU) 2025/2359, jsme doplnili.

**Co ještě uděláme:** Nové akty zachytí týdenní sledování rejstříků Evropské komise a databáze EUR-Lex (odstavec 4.3).

### 3.4 Instituce „MD“ a „Ministerstvo dopravy“

**Příčina a náprava:** Rešerše zapisovaly instituce zčásti zkratkou a zčásti plným názvem. Zkratky jsme nahradili plnými názvy; každá instituce je v nabídce jednou.

### 3.5 MPO jako instituce odpovědná za zákon o dráhách

**Příčina:** Chybné pravidlo, kterým jsme doplňovali odpovědnou instituci záznamům bez ní.

**Co jsme udělali:** Zákon o dráhách a související předpisy mají Ministerstvo dopravy, slovenské předpisy slovenské orgány a mezinárodní smlouvy své organizace. Instituce českých předpisů jsme porovnali se sloupcem „Nositel“ tabulky MPO. Nabídka institucí je rozdělená podle jurisdikce a katalog má filtr jurisdikce.

### 3.6 Zastaralá hláška u energetického zákona

**Znění:** Hláška „Stav ke dni 30.06.2025 – čeká se na podpis prezidenta“.

**Příčina:** Poznámka z rešerše převzatá do popisu směrnice RED III; obdobné interní poznámky obsahovalo 231 popisů.

**Co jsme udělali:** Interní poznámky jsme z veřejných popisů odstranili. Popis právního předpisu nyní přebíráme doslova z jeho úvodního ustanovení (například „§ 1 Předmět úpravy“) a uvádíme, odkud pochází; takto je popsáno 229 předpisů. Kde úvodní ustanovení předmět nepopisuje, napsal jazykový model krátké shrnutí, které web označuje jako přibližné a neověřené.

**Co ještě uděláme:** Popisy normám a předpisům bez vhodného úvodního ustanovení doplní editoři (průběžně).

### 3.7 Připravované předpisy

**Znění:** Systém měl sledovat i připravované předpisy.

**Příčina:** Sledování legislativního procesu nebylo součástí předané verze.

**Co jsme udělali:** Databáze sbírá návrhy předpisů z VeKLEPu, Poslanecké sněmovny, Senátu a Legislativní observatoře Evropského parlamentu. První sběr 20.11.2026 zachytil mimo jiné 35 sněmovních tisků a 9 legislativních postupů EU. Editor u návrhu zaznamená, jak skončil; vyhlášený předpis se s návrhem propojí. Katalog vede 117 připravovaných dokumentů.

**Co ještě uděláme:** Nálezy přímo související s databází posoudí editoři do 18.12.2026, ostatní do 15.01.2027.

### 3.8 Chybějící existující předpisy (tabulky MPO a CDV)

**Příčina:** Úplnost tří rešerší jsme před předáním neměřili.

**Co jsme udělali:** Každý z 90 řádků obou tabulek jsme porovnali s databází a chybějící předpisy, mezi nimi vyhlášky Energetického regulačního úřadu a předpisy báňské bezpečnosti, doplnili. Editoři přijali všech 54 kandidátů z tabulek včetně dalších částí norem a novel LEX OZE. Z 90 řádků je 82 dokumentem databáze a 8 označuje technické komise, nikoli dokumenty (odstavec 4.1). Při dohledávání jsme narazili na drobné nesrovnalosti v tabulce MPO (například řádek „277/2015 Sb.“ odpovídá vyhlášce č. 227/2015 Sb.); podrobnosti uvádí podrobné vypořádání. Obě tabulky hlídá automatický test jako referenční soubor.

### 3.9 Kategorie „Strategie“

Odpověď uvádíme v odstavci 4.2.

### 3.10 Aktuálnost předpisů

Odpověď uvádíme v odstavci 4.3.

### 3.11 Celkové hodnocení a role aplikačního garanta

**Znění:** „V této podobě to rozhodně nemůžeme schválit“; „aplikační garant a MPO nejsou beta-testeři aplikací“.

**Příčina:** Aplikaci jsme testovali jen technicky, nikoli z pohledu uživatele.

**Co jsme udělali:** Scénáře připomínek jsme převedli do automatických testů v prohlížeči, které se spouštějí před každou změnou aplikace (celkem přes 1700 testů). Webovou aplikaci jsme proti vypořádání ověřili prohlídkou, naposledy 28.11.2026 v provozní verzi.

**Co ještě uděláme:** Před opětovným předáním necháme aplikaci projít osobou mimo vývojový tým a výsledky předáme MPO (odstavec 6).

## 4. Odpovědi na otázky MPO

### 4.1 Proč položky „ISO/TC 22“ a obdobné nejsou dokumenty

Položky ISO/TC 22, ISO/TC 193, ISO/TC 268, IEC/TC 105 a CEN/TC 234, 235 a 268 označují technické komise normalizačních organizací, které normy připravují, nikoli dokumenty. Databáze eviduje normy, jež tyto komise vydaly (například řady IEC 62282, ISO 6469, EN 17124). Upozorňujeme, že ISO/TC 268 se zabývá udržitelnými městy (patrně jde o záměnu s CEN/TC 268) a že v tabulce chybí nejdůležitější komise ISO/TC 197 Vodíkové technologie, z jejíchž norem databáze eviduje 52 záznamů. Na přání MPO můžeme u normy uvádět komisi a umožnit podle ní filtrovat.

### 4.2 Kategorie „Strategie“

Kategorii jsme podle návrhu MPO zavedli. Obsahuje 32 dokumentů: Vodíkovou strategii ČR a její aktualizaci, Vodíkovou strategii EU, národní koncepce (Vnitrostátní plán v oblasti energetiky a klimatu, Státní energetickou koncepci, Politiku ochrany klimatu, Národní akční plán čisté mobility), čtrnáct sdělení Evropské komise a odborné podklady k vodíkovému trhu. Osmnáct strategií jsme doplnili podle rešerše v příloze A. Dvě aktualizace, které vláda dosud neschválila, vedeme jako připravované dokumenty. Aktuálnost strategií kontrolujeme čtvrtletně.

### 4.3 Jak bude zajištěna aktuálnost

1. **Sledované zdroje:** registr 78 zdrojů (e-Sbírka, EUR-Lex, VeKLEP, Poslanecká sněmovna a Senát, Legislativní observatoř EP, rejstříky Evropské komise, Věstník ÚNMZ a další) s četností kontroly týdně, měsíčně nebo čtvrtletně.
2. **Fronta kandidátů a dva editoři:** nic se do databáze nedostane automaticky. Nalezený dokument je kandidátem; dokumentem se stane, až ho jeden editor navrhne a druhý potvrdí. Automatický navrhovatel frontu předtřiďuje; přijetí, které navrhne, vždy potvrzuje editor, a každé jeho rozhodnutí lze vrátit. Přijatý dokument se veřejně zobrazí až úplný, tedy s plným textem, popisem, klíčovými slovy a vazbami.
3. **Kontrola platnosti:** u předpisů ČR a EU ověřujeme v e-Sbírce a v databázi Úřadu pro publikace EU, zda jsou účinné nebo zrušené. Databáze vede verze předpisů s daty účinnosti a nové znění převezme v den jeho účinnosti; u norem obdobně přepne nové vydání.
4. **Datum poslední kontroly:** stránka každého dokumentu uvádí, kdy a podle jakého zdroje byl jeho stav naposledy ověřen.
5. **Kontrola záznamů:** údaje dokumentů porovnáváme s úředními rejstříky. Název přebíráme z rejstříku, popis z textu dokumentu; co odvodí jazykový model, označujeme jako neověřené.
6. **Plánovač:** kontroly od 28.11.2026 spouští automaticky server provozní verze; každý běh se zaznamenává.

### 4.4 Připravované předpisy

Návrhy zachycujeme z VeKLEPu, Poslanecké sněmovny, Senátu, Legislativní observatoře Evropského parlamentu, rejstříků Evropské komise a z Věstníku ÚNMZ (návrhy norem). Návrh, který se databáze týká, se stane kandidátem; po přijetí vznikne připravovaný dokument propojený s předpisy, jež mění, a po vyhlášení ho editor převede na vyhlášený předpis. Nástupce VeKLEPu, e-Legislativa, vyžaduje registraci u Ministerstva vnitra, kterou jsme dosud neprovedli.

### 4.5 Editorský přístup pro pracovníky MPO

Nabízíme pracovníkům MPO editorský přístup k databázi. Editor posuzuje kandidáty, navrhuje nové dokumenty a opravy údajů a zaznamenává vyhlášení připravovaných předpisů. Každou změnu navrhuje jeden editor a potvrzuje druhý; každé rozhodnutí se zaznamenává. Účet založíme na žádost MPO, stačí jméno a e-mailová adresa pracovníka.

## 5. Další nedostatky, jež jsme nalezli sami

- **Chybné a zaměněné záznamy:** názvy převzaté z jiného dokumentu, záměny směrnic Seveso III a ATEX, chybná označení norem a duplicitní záznamy. Všech 1506 záznamů jsme 23.11.2026 porovnali s úředními rejstříky a opravy ověřili ve zdroji; 28 aktů EU mimo rozsah databáze jsme vyřadili.
- **Slovenské dokumenty:** 440 slovenských dokumentů, převážně norem STN, jsme z veřejného katalogu skryli; vidí je přihlášený editor.
- **Oblasti katalogu:** filtr „Oblast“ nabízel 238 převzatých hodnot; nyní nabízí 29 českých oblastí navázaných na věcné okruhy databáze.
- **Klíčová slova:** každý dokument má klíčová slova s uvedeným původem (EuroVoc u aktů EU, třídník ICS u norem, jinak odvozená modelem a označená jako neověřená); prohledává je i vyhledávání.
- **Dokumenty bez popisu:** ke kontrole editorem je 465 dokumentů, převážně norem, jejichž popis nelze převzít z chráněného textu.

## 6. Harmonogram

| Termín | Krok | Obsah |
|---|---|---|
| 19.–28.11.2026 (provedeno) | Opravy a nasazení | Opravy údajů, úpravy rozhraní, sběr zdrojů, kontrola záznamů, klíčová slova a oblasti, popisy a verze předpisů, přijetí kandidátů z tabulek MPO a CDV, přenos do provozní verze a spuštění plánovače kontrol. |
| podle možností MPO | Jednání s MPO | Projednání vypořádání a otevřených otázek (odstavec 7), dohoda o postupu opětovného schválení, případně založení editorských účtů. Termín a formu prosíme navrhnout MPO. |
| do 11.12.2026 | Jazykové verze | Vysvětlení jazykových verzí na webu (odstavec 3.1). |
| do 18.12.2026 | Etapa 4 | Posouzení nálezů prvního sběru, interní akceptace osobou mimo vývojový tým, zapracování závěrů jednání. |
| 22.12.2026 | Opětovné předání | Předání výsledku V01 k posouzení s výsledky interní akceptace. |
| do 15.01.2027 | Provoz | Posouzení ostatních nálezů prvního sběru; dále průběžně podle provozního dokumentu. |

Uskuteční-li se jednání později než v prvním prosincovém týdnu, posunou se o stejnou dobu i etapa 4 a opětovné předání.

## 7. Otevřené otázky k jednání

1. **Postup schválení výsledku V01:** jaké podklady MPO očekává, kdo se posouzení zúčastní a jakou formou vystaví potvrzení pro Technologickou agenturu ČR?
2. **Editorské účty:** má MPO zájem o editorský přístup a pro koho?
3. **Referenční soubor:** můžeme tabulky MPO a CDV převzít jako referenční soubor pro měření úplnosti a požádat o jejich průběžné doplňování?
4. **Lhůty posouzení kandidátů:** vyhovuje MPO lhůta dva týdny u týdně kontrolovaných zdrojů a konec čtvrtletí u ostatních?
5. **Kategorie „Strategie“:** souhlasí MPO s jejím názvem a rozsahem včetně dokumentů s okrajovou vazbou na vodík?
6. **Normy podle komisí:** má být komise uvedena na stránce normy a sloužit jako filtr (odstavec 4.1)?

## Příloha A: Strategické dokumenty doplněné z rešerše

Rešerši jsme provedli 19.11.2026 a dokumenty zapsali 20.11.2026. Priorita A znamená přímý vztah k vodíku nebo nadřazený rámec vodíkových předpisů, B rámcový dokument s menším podílem vodíku, C okrajovou vazbu. Plné texty sdělení Komise jsme převzali v češtině z databáze Úřadu pro publikace EU.

| Dokument | Vydavatel, rok | Priorita |
|---|---|---|
| Vnitrostátní plán ČR v oblasti energetiky a klimatu (aktualizace) | MPO, 2024 | A |
| 2. aktualizace Národního akčního plánu čisté mobility | MPO, 2024 | A |
| Státní energetická koncepce ČR | MPO, 2015 | B |
| Politika ochrany klimatu v ČR | MŽP, 2017 | B |
| Plán REPowerEU, COM(2022) 230 | Evropská komise, 2022 | A |
| „Fit for 55“, COM(2021) 550 | Evropská komise, 2021 | A |
| Strategie EU pro integraci energetického systému, COM(2020) 299 | Evropská komise, 2020 | A |
| Sdělení o Evropské vodíkové bance, COM(2023) 156 | Evropská komise, 2023 | A |
| Dohoda o čistém průmyslu, COM(2025) 85 | Evropská komise, 2025 | A |
| AccelerateEU, COM(2026) 370 | Evropská komise, 2026 | A |
| Zelená dohoda pro Evropu, COM(2019) 640 | Evropská komise, 2019 | B |
| Strategie pro udržitelnou a inteligentní mobilitu, COM(2020) 789 | Evropská komise, 2020 | B |
| Průmyslový plán Zelené dohody, COM(2023) 62 | Evropská komise, 2023 | B |
| Revize strategického plánu pro energetické technologie (SET), COM(2023) 634 | Evropská komise, 2023 | C |
| Klimatický cíl pro Evropu na rok 2040, COM(2024) 63 | Evropská komise, 2024 | C |
| Akční plán pro cenově dostupnou energii, COM(2025) 79 | Evropská komise, 2025 | C |
| Průmyslový akční plán pro evropský automobilový průmysl, COM(2025) 95 | Evropská komise, 2025 | C |
| Balíček opatření pro evropské elektrizační soustavy, COM(2025) 1005 | Evropská komise, 2025 | C |
