# Návrh průvodního e-mailu k vypořádání připomínek MPO

> Historie dokumentu:  
> 2026-11-19 jprk Návrh první verze  
> 2026-11-21 jprk Sladěno se stavem po nasazení 20.11.2026 (strategie, fronta kandidátů, připravované předpisy)  
> 2026-11-26 jprk Sladěno se stavem po nasazení 26.11.2026 (kontrola záznamů, klíčová slova, oblasti, RFNBO)  
> 2026-11-28 jprk Sladěno se stavem k 28.11.2026 (přijatí kandidáti, popisy a verze předpisů, adresa provozní verze, termín jednání podle MPO)  
> 2026-11-29 jprk Shrnutí práce od dubna jako vysvětlení zpoždění

Návrh e-mailu, jímž odešleme Ing. Petru Mervartovi (MPO) vypořádání
připomínek k výsledku V01. Odeslání plánujeme po 28.11.2026, kdy jsme obsah databáze přenesli
do provozní verze aplikace (`doc/MPO_VYPORADANI.md`, odstavec 6); provozní
verzi jsme proti vypořádání ověřili 28.11.2026 (`doc/MPO_OVERENI_WEBU.md`). Termín jednání necháváme na MPO; editorské účty
založíme na žádost MPO podle jména a e-mailu zájemce.

**Komu:** Ing. Petr Mervart (petr.mervart@mpo.gov.cz)  
**Kopie:** Ing. Markéta Revíková, Lucie Svobodová (MPO);
Petr Polanský, Tereza Matocha (CDV)  
**Předmět:** RE: NAHYC DP004 - Výsledek V01 "Databáze regulačních předpisů a předrealizačních procesů" – vypořádání připomínek  
**Přílohy:** Vypořádání připomínek MPO k výsledku V01 (DOCX nebo PDF);
Provoz a udržování aktuálnosti databáze regulačních předpisů (DOCX nebo PDF)

---

Vážený pane inženýre,

v příloze Vám zasílám vypořádání připomínek, jež jste spolu s kolegyněmi
vznesl k výsledku V01 „Databáze regulačních předpisů a předrealizačních
procesů“ v e-mailech ze 17.04.2026 a 22.05.2026, a provozní dokument, jenž
popisuje, jak budeme udržovat aktuálnost databáze.

Vypořádání Vám zasílám se zpožděním několika měsíců a telekonferenci, již
jste navrhoval na začátek června, jsme neuskutečnili. Omlouvám se za to.

Připomínky nám ukázaly, že nestačí opravit jednotlivé chybné záznamy. Od
dubna jsme proto databázi i aplikaci z velké části přestavěli. Všech zhruba
1500 záznamů ze tří původních rešerší jsme sjednotili a porovnali
s úředními rejstříky. U předpisů jsme doplnili plné texty, popisy převzaté
z jejich textu a údaje o platnosti a verzích; veřejný katalog dnes nabízí
1051 předpisů a norem. Především jsme ale vybudovali to, co výsledku V01
chybělo: průběžnou údržbu. Databáze sleduje 78 zdrojů včetně připravovaných
předpisů, každý nový dokument prochází frontou kandidátů se schválením
dvěma editory a kontroly platnosti a nových znění běží automaticky na
provozním serveru. Každou změnu aplikace ověřuje přes 1700 automatických
testů, mezi nimi i scénáře z Vašich připomínek. Tato práce trvala déle,
než jsme odhadovali, bez ní by však databáze po opravě jednotlivých chyb
brzy znovu zastarala.
<!-- VOLITELNĚ (rozhodne odesílatel, případně vynechat): Postup zpomalovala
i omezená vývojová kapacita; dalšího vývojáře se nám přes celoroční hledání
zatím nepodařilo získat. -->

Vypořádání nyní předkládáme spolu s úpravami, jež jsou již provedeny
a nasazeny.

Připomínky považujeme za oprávněné. Stručně ke stavu:

* Duplicitní záznamy jsou odstraněny, každý předpis je ve výsledcích
  vyhledávání zobrazen jedním řádkem se štítky jazykových verzí a dotaz
  „RFNBO“ nyní najde 19 dokumentů, každý jednou: akty v přenesené
  pravomoci, směrnice o obnovitelných zdrojích, rozhodnutí o uznání
  certifikačních režimů a další akty EU, české předpisy, jež pojem
  používají, a strategie. Akty k RFNBO, jež v databázi chyběly, jsme
  doplnili.
* Odpovědné instituce jsme opravili (zákony o dráhách mají Ministerstvo
  dopravy, slovenské předpisy slovenské orgány), zastaralá hláška
  a interní poznámky z vývoje jsou z veřejných popisů odstraněny a akty
  v přenesené pravomoci lze vybrat samostatným filtrem.
* Všechny záznamy databáze jsme porovnali s úředními rejstříky (EUR-Lex,
  otevřená data ISO) a navzájem. Chybné názvy a popisy jsme podle zdroje
  opravili, popisy bez doloženého zdroje odstranili, duplicity sloučili
  a akty EU, jež s vodíkovými technologiemi nesouvisejí, vyřadili. Dokumenty
  nově nesou klíčová slova (u aktů EU deskriptory EuroVoc, u norem třídník
  ICS) a filtr oblastí nabízí 29 českých oblastí místo kategorií převzatých
  z podkladových rešerší. Předpisy mají popis převzatý doslova z úvodního
  ustanovení jejich textu a u verzí předpisu uvádíme, které znění to je
  a od kdy je účinné, s odkazem do e-Sbírky nebo EUR-Lexu.
* Obě tabulky předpisů, jež kolegyně zpracovaly, jsme porovnali s databází
  řádek po řádku. Chybějící předpisy, včetně vyhlášek Energetického
  regulačního úřadu a předpisů báňské bezpečnosti, jsme do databáze
  doplnili; z 90 řádků obou tabulek je 82 dokumentem databáze a zbylých 8
  označuje technické komise, jimž se vypořádání věnuje zvlášť. Tabulky
  jsme převzali jako
  referenční soubor, jehož pokrytí hlídá automatický test.
* Kategorii „Strategie“ jsme podle Vašeho návrhu zavedli a doplnili o další
  národní a evropské strategie; obsahuje 32 dokumentů a seznam doplněných
  je v příloze A vypořádání.
* Databáze nově sleduje připravované předpisy (VeKLEP, Poslanecká sněmovna
  a Senát, legislativní postupy EU); první sběr 20.11.2026 zachytil mimo
  jiné 35 sněmovních tisků a 9 legislativních postupů EU, jež posoudí
  editoři. Stránka každého dokumentu uvádí, kdy a v jakém zdroji
  byl jeho stav naposledy ověřen. Kontroly spouští na serveru automaticky
  plánovač podle četnosti, již uvádí provozní dokument.

Úpravy jsou nasazeny v provozní verzi aplikace na adrese
https://nahyc.fel.zcu.cz/h2db/ (stav k 28.11.2026). Co ještě zbývá a v jakých termínech, uvádí
odstavec 6 vypořádání; opětovné předání výsledku V01 navrhujeme na 22.12.2026.

Rád bych vypořádání s Vámi a s kolegyněmi projednal, online nebo osobně.
Prosím Vás o návrh termínu, jenž Vám a kolegyním bude vyhovovat; přizpůsobíme
se mu. Na jednání bych rád dohodl zejména
postup, jímž MPO výsledek V01 po vypořádání připomínek znovu posoudí
a schválí, a jaké podklady k tomu budete potřebovat. Otázky, k nimž
bychom uvítali Vaše stanovisko, shrnuje odstavec 7 vypořádání.

Zároveň nabízíme Vám a Vašim kolegyním editorský přístup k databázi.
Editor může navrhovat nové dokumenty a opravy údajů a posuzovat kandidáty
na doplnění; každou změnu navrhuje jeden editor a potvrzuje druhý, takže
žádná úprava nevstoupí do databáze bez kontroly. Postačí nám jméno
a e-mailová adresa každého zájemce; editorskou část aplikace rádi
představíme na jednání.

Děkuji Vám i kolegyním za důkladné prověření databáze, zejména za obě
tabulky předpisů, jež nám byly velmi užitečné.

S pozdravem

Jan Přikryl
RICE FEL ZČU
