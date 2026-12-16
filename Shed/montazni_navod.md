# Podrobný montážní návod: Zahradní domek s přístřeškem na dřevo 5×3 m (Pyšely)

Tento montážní návod slouží pro stavbu svépomocí na základě schválené technické specifikace (`spec.md`), statického posudku dle Eurokódu 5 (`calc.py`) a 3D CAD modelu (`build_shed.py`).

* **Půdorys celkem:** $5{,}00 \times 3{,}00\text{ m}$ (zastavěná plocha $15{,}0\text{ m}^2$)
* **Uzavřený domek:** $4{,}00 \times 3{,}00\text{ m}$ (vyvýšená provětrávaná podlaha na 9 patkách)
* **Dřevník:** $1{,}00 \times 3{,}00\text{ m}$ (podlaha přímo na terénu: betonová dlažba + 2 rohové patky sloupů)
* **Krov:** Pultová střecha se sklonem $7{,}6^\circ$ ($13{,}3\,\%$) a lehkou plechovou krytinou (trapéz T18)
* **Materiál:** Sušené konstrukční řezivo KVH Nsi C24 (dle nabídky *palubkyrezivo.cz*, Poříčí nad Sázavou)

---

## FÁZE 1: Příprava nářadí, materiálu, kusovník (BOM) a nářezový plán

### 1.1 Potřebné nářadí a vybavení
* **Měření a vytyčení:** Pásmo (min. $10\text{ m}$), tesařský úhelník, zednická šňůra, značkovací kolíky, hadicová vodováha nebo rotační laser, dlouhá hliníková vodováha ($2\text{ m}$).
* **Zemní a betonářské práce:** Motorový nebo ruční zemní vrták $\varnothing 200\text{ mm}$, rýč, lopata, stavební kolečko, míchačka na beton (nebo míchadlo do vrtačky), kbelíky.
* **Tesařské a montážní nářadí:** Pokosová pila s potahem (nebo kvalitní ruční okružní pila s vodicí lištou), aku vrtačka a rázový utahovák s bity Torx (T20, T25, T30, T40), tesařské kladivo, dláto, sada tesařských svěrek (min. 4 ks).
* **Bezpečnostní pomůcky:** Pracovní rukavice, ochranné brýle, chrániče sluchu, respirátor při řezání OSB.

---

### 1.2 Souhrnný kusovník dřeva (KVH C24) a orientační rozpočet

Ceny jsou kalkulovány ze základní skladové kubíkové sazby prodejce *palubkyrezivo.cz* (cca $14\,060\text{ Kč/m}^3$ bez DPH, tj. $17\,013\text{ Kč/m}^3$ s DPH 21 %):

| Konstrukční prvek | Profil [mm] | Čistá délka [m] | Počet ks | Celkem [bm] | Cena/bm bez DPH | Cena celkem s DPH |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Podélné průvlaky roštu** | $100 \times 160$ | $4{,}00$ | 3 | $12{,}0$ | $225\text{ Kč}$ | $3\,267\text{ Kč}$ |
| **Lemovací příčníky roštu** | $100 \times 160$ | $1{,}40$ | 4 | $5{,}6$ | $225\text{ Kč}$ | $1\,524\text{ Kč}$ |
| **Krokve pultové střechy** | $60 \times 120$ | $3{,}64$ | 10 | $36{,}4$ | $101\text{ Kč}$ | $4\,463\text{ Kč}$ |
| **Pozednice / věnce střechy** | $60 \times 120$ | $5{,}00$ | 2 | $10{,}0$ | $101\text{ Kč}$ | $1\,226\text{ Kč}$ |
| **Podlahové polštáře domku** | $60 \times 120$ | $1{,}40$ | 14 | $19{,}6$ | $101\text{ Kč}$ | $2\,403\text{ Kč}$ |
| **Překlady otvorů (okno/dveře)**| $60 \times 120$ / $100 \times 120$ | $1{,}20$ | 2 | $2{,}4$ | $125\text{ Kč}$ | $363\text{ Kč}$ |
| **Sloupky a prahy stěn** | $60 \times 100$ | různé ($2{,}0\text{--}4{,}0$) | cca 32 | $82{,}0$ | $84\text{ Kč}$ | $8\,335\text{ Kč}$ |
| **Sloupy přístřešku (dřevník)** | $100 \times 100$ | $2{,}50$ | 2 | $5{,}0$ | $141\text{ Kč}$ | $851\text{ Kč}$ |
| **CELKEM KVH HRANOLY** | | | | **$173{,}0\text{ bm}$** | | **cca $22\,432\text{ Kč}$** |

---

### 1.3 Ostatní materiál a spojovací prvky
* **Založení:**
  * 11 ks plastových trubek KG DN200 (zkrácené na délku $800\text{--}900\text{ mm}$).
  * Cca $0{,}28\text{ m}^3$ betonu C16/20 (cca 18–20 pytlů suché směsi $25\text{ kg}$).
  * 11 ks armovacích prutů roxor $\varnothing 10\text{--}12\text{ mm}$ délky $700\text{ mm}$.
  * 11 ks ocelových kotevních U-patek šířky $100\text{ mm}$ s prolisem (případně stavitelných M24).
  * 1 role těžkého asfaltového pásu (IPA) pod dřevěné nosníky.
* **Spojovací kování a vruty:**
  * 14 ks ocelových trámových botek (třmenů) $60 \times 120\text{ mm}$ pro podlahové polštáře.
  * 40 ks tesařských úhelníků s prolisem $70 \times 70 \times 55\text{ mm}$.
  * 30 ks konstrukčních talířových vrutů $8 \times 200\text{ mm}$ (kotvení krokví a pozednic).
  * 50 ks talířových vrutů $8 \times 120\text{ mm}$ (spojení rohových stěn a roštu).
  * 500 ks tesařských vrutů se zápustnou hlavou $5 \times 100\text{ mm}$ a $5 \times 80\text{ mm}$ (rámové stěny).
  * 250 ks vrutů do dřevotřísky $4{,}5 \times 60\text{ mm}$ (kotvení OSB podlahy).
* **Plošné materiály a střecha:**
  * 4 ks desek OSB 3 tl. $22\text{ mm}$ 4PD ($2500 \times 625\text{ mm}$) na podlahu domku ($12\text{ m}^2$).
  * $25\text{ m}^2$ difuzní podstřešní fólie (135 g/m²).
  * $60\text{ bm}$ střešních latí a kontralatí $40 \times 60\text{ mm}$.
  * $22\text{ m}^2$ trapézového plechu T18 (lakovaný oboustranně, délka tabulí $3{,}70\text{ m}$).
  * 150 ks farmářských vrutů $4{,}8 \times 35\text{ mm}$ s EPDM těsněním.
  * Okapový systém (žlab $5\text{ m}$, 1 svod, čela, háky, závětrné lišty a okapnice).
* **Dřevník (podlaha na zemi):**
  * $4\text{ m}^2$ netkané geotextilie (200 g/m²).
  * Cca $0{,}4\text{ m}^3$ drceného kameniva frakce 16/32 a 4/8.
  * 18 ks betonových dlaždic $40 \times 40 \times 5\text{ cm}$ (nebo zámková dlažba).

---

### 1.4 Nářezový plán z obchodních délek KVH ($5{,}0\text{ m}$)
Pro minimalizaci prořezu je nářez optimalizován na standardní nákupní délky **$5{,}0\text{ m}$**:

1. **Profil $100 \times 160\text{ mm}$ (potřeba 5 ks po $5{,}0\text{ m}$):**
   * Tyč 1: $1\times 4000\text{ mm}$ (podélník Y=0) + $1\times 1000\text{ mm}$ (zbytek/lem)
   * Tyč 2: $1\times 4000\text{ mm}$ (podélník Y=1.5) + $1\times 1000\text{ mm}$
   * Tyč 3: $1\times 4000\text{ mm}$ (podélník Y=3.0) + $1\times 1000\text{ mm}$
   * Tyč 4: $3\times 1400\text{ mm}$ (lemovací příčníky) $\rightarrow 4200\text{ mm}$ (prořez $800\text{ mm}$)
   * Tyč 5: $1\times 1400\text{ mm}$ (lemovací příčník) + zbytek
2. **Profil $60 \times 120\text{ mm}$ (potřeba 17 ks po $5{,}0\text{ m}$):**
   * Krokve (10 ks délky $3640\text{ mm}$): Z každé $5\text{m}$ tyče se uřízne $1\times$ krokev $3640\text{ mm}$ + $1\times$ podlahový polštář $1360\text{ mm}$! *(Prořez je nulový).*
   * Z 10 tyčí tak získáte **všech 10 krokví i 10 polštářů**.
   * Zbylé 4 polštáře: $1\times 5\text{m}$ tyč $\rightarrow 3\times 1400\text{ mm}$ ($4200\text{ mm}$) + $1$ polštář z další tyče.
   * Pozednice: $2\times 5000\text{ mm}$ tyč (celá bez řezání).
   * Překlady: $1\times 5\text{m}$ tyč na překlad dveří a okna.
3. **Profil $60 \times 100\text{ mm}$ (stěny):**
   * Standardní sloupky čelní stěny ($2430\text{ mm}$): z jedné $5\text{m}$ tyče vyjdou přesně $2\text{ ks}$ sloupků ($2\times 2430 = 4860\text{ mm}$, prořez pouze $140\text{ mm}$).
   * Sloupky zadní stěny ($2030\text{ mm}$): z jedné $5\text{m}$ tyče vyjdou $2\text{ ks}$ ($4060\text{ mm}$, zbytek $940\text{ mm}$ použitelný na zkrácené paždíky okna).

---

## FÁZE 2: Vytyčení půdorysu a betonáž patek (11 ks)

```
Y = 3.0 m (zadní stěna)   [P7] --------- [P8] --------- [P9] ------------ [P11 - sloup dřevníku]
                           |              |              |
Y = 1.5 m (střed domku)   [P4] --------- [P5] --------- [P6]              (dlažba na zemi)
                           |              |              |
Y = 0.0 m (čelní stěna)   [P1] --------- [P2] --------- [P3] ------------ [P10 - sloup dřevníku]

                          X = 0.0 m      X = 2.0 m      X = 4.0 m         X = 5.0 m
                          <----------- UZAVŘENÝ DOMEK ----------->        <--- DŘEVNÍK --->
```

### 2.1 Vytyčení a pravoúhlost
1. Vyznačte rohové body $P_1$ a $P_3$ na přední linii ($4{,}00\text{ m}$).
2. Pomocí **tesařského trojúhelníku 3-4-5** vyneste pravý úhel k bodu $P_7$ ($3{,}00\text{ m}$).
3. **Kritická kontrola:** Změřte obě úhlopříčky domku:
   $$D = \sqrt{4{,}00^2 + 3{,}00^2} = 5{,}00\text{ m}$$
   Obě úhlopříčky $P_1\text{--}P_9$ a $P_3\text{--}P_7$ musí mít přesně **$5000\text{ mm}$** ($\pm 3\text{ mm}$).
4. V ose $X = 5{,}00\text{ m}$ vytyčte zbývající dvě patky $P_{10}$ a $P_{11}$ pro dřevník.

### 2.2 Vrtání a betonáž KG DN200
1. Vyvrtejte 11 děr $\varnothing 200\text{ mm}$ do nezámrzné hloubky **$800\text{--}900\text{ mm}$**.
2. Na dno nasypte $100\text{ mm}$ štěrku (frakce 16/32) a udusejte sochorovou tyčí.
3. Vložte plastové trubky KG DN200 seříznuté tak, aby jejich horní hrana byla cca **$100\text{ mm}$ nad terénem**.
4. Pomocí laseru nebo hadicové vodováhy srovnejte všech 11 trubek do **naprosté vodorovné roviny**.
5. Vybetonujte trubky směsí C16/20, vložte do středu roxor $\varnothing 10\text{ mm}$ a do čerstvého betonu usaďte **ocelové kotevní U-patky** orientované podélně v ose X.
6. Nechte beton zrát minimálně 5–7 dní před plným zatížením.

---

## FÁZE 3: Montáž spodního roštu, podlahy a založení dřevníku

```
        +-----------------------------------+
        |       OSB 3 ZÁKLOP tl. 22 mm      |
        +===================================+
        | Polštáře 60x120 mm po 500 mm      |
        +-----------------------------------+
        | Průvlaky 100x160 mm na patkách    |
        +-----------------------------------+
        | Asfaltový pás (IPA) + U-patka     |
        +-----------------------------------+
        | Betonový pilíř KG DN200           |
```

### 3.1 Montáž nosného roštu domku (4×3 m)
1. Na ocelové U-patky položte pásky těžké asfaltové lepenky (IPA), které zamezí vzlínání vlhkosti do dřeva.
2. Položte **3 hlavní podélné průvlaky $100 \times 160\text{ mm}$ délky $4{,}00\text{ m}$** do U-patek v osách $Y = 0$, $Y = 1{,}5\text{ m}$ a $Y = 3{,}0\text{ m}$. Přišroubujte je k patkám vruty do kování $5 \times 50\text{ mm}$.
3. Do polí mezi podélníky vložte příčné lemovací hranoly $100 \times 160\text{ mm}$ délky $1400\text{ mm}$ na levé a pravé hraně domku a spojte je konstrukčními vruty $8 \times 160\text{ mm}$.

### 3.2 Montáž podlahových polštářů a mřížky proti hlodavcům
1. Na vnitřní strany průvlaků připevněte **ocelové trámové botky $60 \times 120\text{ mm}$** v osové rozteči **$500\text{ mm}$**.
2. Vložte 14 ks podlahových nosníků **$60 \times 120\text{ mm}$** (délka $1400\text{ mm}$) a ukotvěte je konvexními hřebíky nebo vruty do kování $4 \times 40\text{ mm}$.
3. Po celém vnějším obvodu roštu přisponkujte **perforovanou pozinkovanou mřížku proti myším**.

### 3.3 Záklop podlahy z OSB desek
1. Pokládejte desky **OSB 3 tl. $22\text{ mm}$ 4PD** kolmo na polštáře s přesahem spár (na vazbu o min. $50\text{ cm}$).
2. Do per nanášejte polyuretanové lepidlo třídy D4.
3. Šroubujte vruty $4{,}5 \times 60\text{ mm}$ po obvodu každých $150\text{ mm}$, v ploše po $250\text{ mm}$.

### 3.4 Terénní podlaha dřevníku
1. V prostoru dřevníku ($1{,}0 \times 3{,}0\text{ m}$) odstraňte ornici do hloubky $15\text{--}20\text{ cm}$.
2. Rozprostřete geotextilii, navezte $10\text{ cm}$ štěrku 16/32 a důkladně udusejte vibrační deskou nebo pěchem.
3. Dosypte $3\text{--}4\text{ cm}$ kladecího štěrku 4/8, stáhněte latí a položte **mrazuvzdornou betonovou dlažbu $40 \times 40 \times 5\text{ cm}$**.

---

## FÁZE 4: Sestavení a vztyčení obvodových stěn a překladů

```
ČELNÍ STĚNA (Y=0):                   ZADNÍ STĚNA (Y=3.0 m):
+-------------------------------+    +-------------------------------+
|      HORNÍ VAZNICE 60x100     |    |      HORNÍ VAZNICE 60x100     |
|---+---+---+-------+---+---+---|    |---+---+---+---+---+---+---+---|
|   |   |   |PŘEKLAD|   |   |   |    |   |   |   |   |   |   |   |
|   |   |   |100x120|   |   |   |    |   |   |   |   |   |   |   |
|   |   |   | OKNO  |   |   |   |    |   |   |   |   |   |   |   |
|   |   |   |1000x  |   |   |   |    |   |   |   |   |   |   |   |
|   |   |   | 800   |   |   |   |    |   |   |   |   |   |   |   |
|   |   |   |PARAPET|   |   |   |    |   |   |   |   |   |   |   |
|   |   |   |---+---|   |   |   |    |   |   |   |   |   |   |   |
|===+===+===+===+===+===+===+===|    |===+===+===+===+===+===+===+===|
|      SPODNÍ PRÁH 60x100       |    |      SPODNÍ PRÁH 60x100       |
+-------------------------------+    +-------------------------------+
Výška = 2550 mm                      Výška = 2150 mm
```

### 4.1 Výroba stěnových rámů naležato
Rámy stěn sestavujte přímo na hotové rovné OSB podlaze:
1. **Přední stěna (délka $4{,}00\text{ m}$, celková výška $2{,}55\text{ m}$):**
   * Spodní práh a horní vaznice $60 \times 100\text{ mm}$ délky $4000\text{ mm}$.
   * Běžné sloupky $60 \times 100\text{ mm}$ délky **$2430\text{ mm}$**.
   * Vytvoření okenního otvoru ($1000 \times 800\text{ mm}$ na $X = 1500\text{--}2500\text{ mm}$): parapetní paždík ve výšce $1100\text{ mm}$, nosný překlad **KVH $100 \times 120\text{ mm}$**, boční zdvojené sloupky (King a Jack studs).
2. **Zadní stěna (délka $4{,}00\text{ m}$, celková výška $2{,}15\text{ m}$):**
   * Spodní práh a horní vaznice délky $4000\text{ mm}$.
   * Sloupky $60 \times 100\text{ mm}$ délky **$2030\text{ mm}$** v modulu $625\text{ mm}$.
3. **Levá boční stěna (délka $3{,}00\text{ m}$, pultový sklon):**
   * Dveřní otvor pro průchod $800 \times 1970\text{ mm}$ (stavební otvor $900 \times 2050\text{ mm}$).
   * Nosný překlad dveří **KVH $60 \times 120\text{ mm}$**, přerušený spodní práh.
4. **Dělící stěna domku a dřevníku ($X = 4{,}00\text{ m}$):**
   * Plnostěnný sloupkový rám kopírující sklon střechy.

### 4.2 Vztyčení, provizorní ztužení a rohy
1. Vztyčte zadní stěnu, zkontrolujte svislost vodováhou a zajistěte ji šikmou latí k podlaze.
2. Vztyčte přední stěnu a boční stěny.
3. Propojte rohy stěn: sešroubujte vnější a vnitřní sloupky konstrukčními vruty $8 \times 120\text{ mm}$ po $400\text{ mm}$.
4. Spodní prahy prošroubujte přes OSB desku do nosného roštu vruty $6 \times 120\text{ mm}$.
5. Na horní vaznici namontujte **druhou vrstvu věnce (Double Top Plate)** tak, aby překrývala rohové spoje stěn (svázání stavby).
6. **Sloupy dřevníku ($X = 5{,}00\text{ m}$):**
   * Usaďte 2 hranoly $100 \times 100\text{ mm}$ do patek $P_{10}$ a $P_{11}$.
   * Pod horním věncem namontujte úhlopříčné ztužující pásky $60 \times 100\text{ mm}$ pod úhlem $45^\circ$.

---

## FÁZE 5: Montáž pultové střechy, krovu a krytiny

```
SPÁD STŘECHY 7.6° (délka krokve 3632 mm)
======================================= Trapézový plech T18
--------------------------------------- Střešní latě 40x60 mm
||||||||||||||||||||||||||||||||||||||| Kontralatě 40x60 + difuzní fólie
[KROKEV 60x120 mm]
  \___ (sedlo 25 mm)                      \___ (sedlo 25 mm)
  [POZEDNICE 60x120]                      [POZEDNICE 60x120]
  Čelní stěna (2.55 m)                    Zadní stěna (2.15 m)
  Převis 300 mm                           Převis 300 mm + žlab
```

### 5.1 Pozednice a krokve
1. Na přední stěnu ($Z = 2810\text{ mm}$) a zadní stěnu ($Z = 2410\text{ mm}$) osaďte **pozednice KVH $60 \times 120\text{ mm}$ délky $5{,}00\text{ m}$**. Přitáhněte je k věnci stěn talířovými vruty $8 \times 160\text{ mm}$ po $600\text{ mm}$.
2. Připravte **10 kusů krokví KVH $60 \times 120\text{ mm}$ délky $3632\text{ mm}$**:
   * Zářez (tesařské sedlo) hloubky $25\text{ mm}$ pod úhlem $7{,}6^\circ$ na styku s pozednicemi.
   * Přesah vpředu: $300\text{ mm}$, přesah vzadu: $300\text{ mm}$.
3. Krokve osaďte v osové rozteči **$625\text{ mm}$** (krajní krokve leží s přesahem $250\text{ mm}$ mimo stěny).
4. Kotvení krokve do pozednice: shora talířový vrut **$8 \times 200\text{ mm}$** pod úhlem + z boku pojistný tesařský úhelník.

### 5.2 Skladba střešního pláště
1. Přes krokve natáhněte **difuzní podstřešní fólii** v pásech rovnoběžných s okapem (přesah pásů $15\text{ cm}$).
2. Podél krokví přitlučte **kontralatě $40 \times 60\text{ mm}$**, které vytvoří $40\text{mm}$ větrací mezeru.
3. Kolmo na kontralatě přišroubujte **střešní latě $40 \times 60\text{ mm}$** s roztečí cca $350\text{ mm}$.
4. Namontujte podokapní žlabové háky (spád $5\text{ mm/m}$), okapové žlaby a okapový plech.
5. Položte tabule **trapézového plechu T18**. Šroubujte je do spodní vlny farmářskými vruty $4{,}8 \times 35\text{ mm}$ s EPDM těsněním (cca 6–8 ks/m²).
6. Namontujte boční závětrné lišty a horní lemování.

---

## FÁZE 6: Fasádní obklad, odvětrávaný sokl a finální nátěry

### 6.1 Zavětrování a odvětrávaný sokl
1. Obvodové stěny domku opláštěte konstrukčními deskami OSB 3 tl. $12\text{ mm}$ (nebo diagonálními vzpěrami), čímž získá celá stavba absolutní prostorovou tuhost.
2. Na OSB desky připevněte difuzní větrotěsnou fasádní membránu.
3. Přibijte svislé větrací latě $30 \times 50\text{ mm}$ pro vytvoření provětrávané fasádní dutiny.
4. **Detail soklu u podlahy:** Na spodní hranu latí namontujte **hliníkový perforovaný soklový profil (větrací mřížku)**. Tím je zajištěno nasávání vzduchu do fasády a trvalá ochrana proti vniknutí hlodavců a hmyzu.

### 6.2 Finální obklad a nátěrový systém
1. Namontujte dřevěný fasádní obklad (smrkové palubky tl. $19\text{ mm}$, profil Rhombus nebo překládaná prkna).
2. Osaďte dveře a okno s parotěsným a komprimačním zapravením spár.
3. **Ochranné nátěry:**
   * 1× hloubková biocidní impregnace proti hnilobě a dřevokaznému hmyzu (Bochemit QB / Lignofix).
   * 2× tenkovrstvá syntetická nebo olejová lazura s UV filtrem (odstín pinie / dub / teak).
4. Vnitřní prostor opatřete regálovým systémem a nájezdovou rampou pro skútr z rýhovaného plechu nebo fošny.

---

## Kontrolní body přejímky stavby (Checklist)

* [ ] **Základy:** Všechny patky v rovině $\pm 2\text{ mm}$, úhlopříčky domku $5000\text{ mm}$ ($\pm 3\text{ mm}$).
* [ ] **Hydroizolace:** Asfaltový pás spolehlivě odděluje ocel/beton a dřevěný trám.
* [ ] **Podlaha:** Žádné prohýbání či vrzání při zatížení dospělou osobou na rozponu $1{,}5\text{ m}$.
* [ ] **Stěny:** Svislost stěn v obou směrech zkontrolována olovnicí/vodováhou.
* [ ] **Otvory:** Úhlopříčky dveřního i okenního rámu jsou shodné (rámy pravoúhlé).
* [ ] **Odvětrání:** Větrací mezera pod podlahou i za fasádou je průchozí a chráněná mřížkou.
* [ ] **Střecha:** Šrouby krytiny dotaženy tak, aby těsnění EPDM mírně přesahovalo, ale nebylo deformované.
