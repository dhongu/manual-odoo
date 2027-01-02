# Vânzări la distanță în UE: pragul OSS

Când vindeți bunuri unei persoane fizice din alt stat al Uniunii Europene și le expediați din România, TVA depinde de volumul acestor vânzări. Dacă firma este stabilită numai în România, se aplică un prag: cât timp totalul anual nu depășește 10.000 de euro și nici anul precedent nu l-a depășit, facturați cu TVA din România. De la depășirea pragului, datorați TVA în statul clientului, cu cota acelui stat. Aceeași regulă și același prag se aplică serviciilor electronice, de telecomunicații și de radiodifuziune prestate către persoane neimpozabile.

Regimul OSS (One Stop Shop) vă scutește de înregistrarea în scopuri de TVA în fiecare stat: declarați trimestrial la ANAF, prin D398, toată taxa datorată în celelalte state. Articolul acesta arată cum urmăriți pragul și cum treceți la taxele statelor. Declarația este în [Declarația specială de TVA (D398)](d398.md).

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Clienții au țara completată, iar persoanele fizice nu au cod de TVA. Odoo recunoaște astfel vânzările la distanță.
- Dacă livrați în altă țară decât cea a clientului, documentul are adresa de livrare corectă. Contează țara unde ajunge marfa.
- Moneda EUR este activă și are cursuri. Vedeți [Monede și cursuri](monede-si-cursuri.md).
- Serviciile și bunurile au taxe diferite pe produs. Vedeți [Taxele implicite pentru servicii](taxe-servicii.md).

## 1. Pregătiți taxele de sub prag

Sub prag, vânzarea la distanță are TVA din România, dar se declară separat, la rd. 17 din D300. Odoo are pentru ea taxele **21% VD** și **11% VD**, pe care nu le aplică singur. În plus, poziția fiscală **Regim intracomunitar scutit**, pusă automat persoanelor fizice din UE, înlocuiește cota de 21% cu 0%, ca la o livrare către o firmă. Corectați ambele înainte de prima vânzare.

- Deschideți **Contabilitate → Configurare → Contabilitate → Taxe** și taxa de vânzare **0% EU G**. În **Poziție fiscală**, ștergeți eticheta **Regim intracomunitar scutit** și lăsați **Schema intracomunitară (TVA)**, folosită pentru firme. Salvați și faceți la fel pentru **0% EU S**.
- Deschideți taxa **21% VD**. În **Poziție fiscală** ①, adăugați **Regim intracomunitar scutit**, iar în **Înlocuiește** ②, **21% G**. Salvați.
- Dacă vindeți bunuri cu cotă redusă, faceți la fel pentru **11% VD**, care înlocuiește **11% G**.

![Taxa 21% VD, legată de poziția fiscală a persoanelor fizice din UE](images/oss_01_taxa_vd.png)

Verificați apoi o factură în ciornă către o persoană fizică din UE:

| Ce vindeți | Taxa de pe linie | D300 |
|---|---|---|
| Bunuri expediate în alt stat UE | **21% VD**, pusă de Odoo | rd. 17 |
| Servicii electronice, de telecomunicații, de radiodifuziune | **21% VD**, aleasă de dumneavoastră pe linie în loc de **21% S** | rd. 17 |
| Servicii obișnuite, de exemplu consultanță | **21% S** | rd. 9 |

Nu puneți **21% VD** pe produs: facturile către ceilalți clienți ar ieși fără TVA. Facturile confirmate înainte nu se schimbă, deci căutați-le pe cele cu 0% sau **21% G**.

D300 cere și totalul acestor vânzări, fără TVA, pe anul precedent și pe anul curent. Odoo lasă zero în ambele câmpuri. Completați-le în formularul PDF al ANAF, înainte de depunere. În exemplul de la pasul 3, decontul pe noiembrie are 43.350 de lei pentru anul curent.

## 2. Stabiliți pragul și avertizarea

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **OSS — Prag €10.000 (B2C UE)**.
- Lăsați **Înregistrat OSS** ① nebifat cât timp firma nu este înscrisă în regim.
- Verificați **Prag OSS (EUR/an)** ② și **Avertizare la % din prag** ③. La 80%, avertizarea începe de la 8.000 de euro.
- Apăsați **Salvează**.

![Setările pragului OSS](images/oss_02_setari.png)

:::{important}
Codul fiscal fixează echivalentul pragului la 46.337 lei (art. 278^1 alin. (5)), pe când Odoo compară totalul în euro cu 10.000. La un curs de 5,10 lei, suma din lege înseamnă numai 9.085 de euro. Pentru o avertizare mai apropiată de pragul în lei, scrieți în **Prag OSS (EUR/an)** rezultatul împărțirii 46.337 la cel mai mare curs din an. Calculul este aproximativ, deci comparați și totalul în lei. Textele avertizărilor arată în continuare 10.000.
:::

## 3. Urmăriți totalul anului

- Deschideți **Contabilitate → Raportare → Verificare Prag OSS**.
- Alegeți **Anul** și apăsați **Verifică**.
- Citiți totalul ①, procentul ② și statusul ③.

![Verificarea pragului pe 2026, cu 8.500 de euro și statusul de atenționare](images/oss_03_verificare.png)

În exemplu, firma a avut în 2026 patru documente către persoane fizice, la un curs constant de 5,10 lei:

| Data | Document | Fără TVA | Total cumulat |
|---|---|---|---|
| 6 octombrie | Factură, client din Franța | 3.000 EUR | 3.000 EUR |
| 20 octombrie | Notă de credit pentru factura din Franța | −500 EUR | 2.500 EUR |
| 3 noiembrie | Factură, client din Germania | 5.000 EUR | 7.500 EUR |
| 16 noiembrie | Factură în lei, client din Germania | 5.100 lei = 1.000 EUR | 8.500 EUR |

Totalul adună vânzările către toate statele, fără TVA, din documentele confirmate. Notele de credit se scad în anul datei lor, iar sumele în altă monedă se convertesc la cursul din data facturii. În lei, totalul exemplului este 43.350, deci sub prag.

Vânzările către firme cu cod de TVA, către clienți din afara UE și cele livrate în România nu se numără. Trei lucruri le verificați dumneavoastră:

- **Serviciile obișnuite.** Odoo le numără, deși în prag intră numai cele electronice, de telecomunicații și de radiodifuziune. Scădeți-le.
- **Vânzările fără factură.** Bonurile și comenzile nefacturate nu apar în total.
- **Anul precedent.** Rulați verificarea și pentru el. Dacă a depășit pragul, TVA din statul clientului se aplică de la 1 ianuarie, chiar dacă totalul anului nou este mic.

La statusurile **Atenție** și **Depășit**, factura către un client de acest fel arată și un mesaj galben ①. El nu oprește confirmarea și nu schimbă taxa. Mesajul folosește totalul anului în care vă aflați, nu al anului facturii, deci nu vă avertizează în ianuarie pentru depășirea din anul trecut.

![Avertismentul de pe factură](images/oss_04_avertisment.png)

## 4. Activați taxele statelor

Regula se schimbă din momentul depășirii. De aceea, înainte de a confirma o factură mare, adunați valoarea ei la total. În exemplu, urmează pe 2 decembrie o vânzare de 2.000 de euro către Germania: 8.500 + 2.000 = 10.500, deci factura are deja TVA din Germania, pe toată valoarea. Confirmați cu un consultant tratamentul facturii care trece pragul.

- Depuneți la ANAF, în format electronic, declarația de începere a activității în regimul OSS. Odoo nu face înscrierea. Puteți opta pentru TVA din statul clientului și sub prag, caz în care opțiunea se aplică cel puțin doi ani calendaristici.
- Respectați termenul. Regimul începe din trimestrul următor declarației. Poate începe chiar de la prima livrare, dacă depuneți declarația până la data de 10 a lunii următoare ei: în exemplu, până la 10 ianuarie 2027. Altfel, pentru livrările de dinainte vă înregistrați în scopuri de TVA direct în statul clientului.
- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Taxe**, și apăsați **Mapare taxe OSS** ①.

![Butonul Mapare taxe OSS](images/oss_05_mapare.png)

Odoo creează câte o poziție fiscală pentru fiecare stat, de exemplu **OSS B2C Germania**, și taxele cu cotele lui. De acum, ele se pun singure pe facturile noi către persoanele fizice din acel stat. Nu apăsați butonul mai devreme, fiindcă pozițiile se aplică îndată, indiferent de prag.

## 5. Completați și verificați taxele

Fiecare taxă nouă înlocuiește o singură taxă românească. De obicei, cota de 21% pentru bunuri este preluată, dar cea pentru servicii și cota de 11% nu. Un produs cu o taxă nepreluată ajunge pe factură **fără TVA**, fără niciun avertisment.

- Deschideți **Contabilitate → Configurare → Contabilitate → Taxe** și taxa statului în care vindeți, de exemplu **19.0% DE TVA**.
- Verificați **Poziție fiscală** ①.
- În **Înlocuiește** ②, adăugați taxele românești lipsă: **21% S** dacă vindeți servicii electronice și, la cota redusă, **11% G** sau **11% S**.
- Nu adăugați taxele **VD**. Produsele poartă **21% G**, pe care poziția statului o înlocuiește direct.
- Comparați cota cu cea în vigoare în statul respectiv. Odoo propune o corespondență generală. Un produs cu cotă redusă în România poate avea cota standard în alt stat, iar cotele se pot schimba după livrarea programului.

![Taxa pentru Germania, după adăugarea taxei de servicii](images/oss_06_taxa_stat.png)

Repetați pentru fiecare stat în care vindeți. Apoi, în secțiunea **OSS — Prag €10.000 (B2C UE)** din setări, bifați **Înregistrat OSS** ① și apăsați **Salvează** ②. Bifa oprește numai avertizările. Taxele se schimbă prin pasul 4.

![Firma marcată ca înregistrată în OSS](images/oss_07_inregistrat.png)

## 6. Verificați facturile de după prag

- Creați factura ca de obicei. În fila **Alte informații**, **Poziție fiscală** trebuie să fie **OSS B2C Germania**.
- Verificați taxa de pe linie ① și totalul ②: 2.000 + 380 = 2.380 de euro.

![Factura către Germania cu TVA de 19%](images/oss_08_factura.png)

- După confirmare, deschideți fila **Elemente jurnal**. TVA este într-un cont separat, 442701 „TVA colectată OSS” ①.

![Nota facturii, cu TVA pe contul OSS](images/oss_09_nota.png)

| | Înainte de prag, 3 noiembrie | După prag, 2 decembrie |
|---|---|---|
| Valoare fără TVA | 5.000 EUR = 25.500 lei | 2.000 EUR = 10.200 lei |
| Taxă | **21% VD**, România | **19.0% DE TVA**, Germania |
| TVA | 5.355 lei, în 4427 | 1.938 lei, în 442701 |
| Client, în 4111 | 30.855 lei | 12.138 lei |
| Se declară în | [D300](decontul-de-tva-d300-generare-verificare-si-depunere.md), rd. 17 | [D398](d398.md), iar baza și în D300, rd. 3 |

Odoo nu pune baza vânzărilor OSS la rd. 3. O adăugați dumneavoastră în formularul PDF al ANAF, înainte de depunere, după ce confirmați rândul cu consultantul. Calculul este în [D398](d398.md), pasul 2.

O notă de credit emisă după trecerea la OSS pentru o factură de dinainte păstrează TVA din România. Creați-o din factura inițială, cu butonul **Notă credit**, ca taxa să fie cea corectă. Dacă vânzarea a fost declarată într-un decont depus, schimbați pe ciornă **21% VD** în **21% VD REG**, care merge la rd. 18.

## Ce nu intră în regim

| Operațiune | Unde o tratați |
|---|---|
| Vânzări către firme cu cod de TVA valid din UE | Livrare intracomunitară, în [D390](d390-declaratie-recapitulativa-ue.md). |
| Bunuri expediate în afara UE | Export, dacă puteți dovedi că bunurile au ieșit din UE. Nu ajunge ca clientul să fie din afara UE. |
| Bunuri pe care le montați la client, direct sau printr-o firmă care lucrează în numele dumneavoastră | TVA se datorează în statul montajului. Discutați cu un consultant înregistrarea în acel stat. Dacă montajul este făcut de altcineva, ales de client, cereți o analiză separată. |
| Bunuri predate clientului în România | TVA din România, oricare ar fi țara clientului. |
| Bunuri expediate din afara UE | Regimul de import (IOSS), cu declarație lunară separată, numai pentru loturi de cel mult 150 de euro, fără produse accizabile. |
| Bunuri expediate dintr-un depozit din alt stat UE | Nu se numără corect în verificare și nu se completează în D398 din Odoo. Le declarați în formularul ANAF. |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura după prag nu are TVA. | Taxa produsului nu este în **Înlocuiește**. Completați-o ca la pasul 5, apoi refaceți linia facturii. |
| Serviciu obișnuit, de exemplu consultanță, pentru o persoană fizică din UE. | TVA este din România. După pasul 4, alegeți poziția **Regimul național (TVA)** și apăsați **Actualizează taxele și conturile**, ca linia să aibă **21% S**. |
| Serviciu legat de un imobil, transport de călători sau eveniment din alt stat UE, pentru o persoană fizică. | TVA este din acel stat de la prima vânzare, fără prag, și se poate declara prin OSS. La fel, din 1 septembrie 2025, evenimentele online, cu TVA din statul clientului. Odoo nu le recunoaște, deci alegeți pe linie taxa acelui stat, creată la pasul 4, și nu le socotiți în prag. |
| Taxele **21% VD** și **11% VD** lipsesc din listă. | Cereți administratorului să instaleze sau să actualizeze funcțiile pentru D300. |
| Vindeți prin magazinul online. | Faceți o [comandă de test](../website/comanda-online-in-calitate-de-client.md) cu adresă din alt stat și verificați taxa înainte de facturare. |

## Articole conexe

- [Declarația specială de TVA (D398)](d398.md)
- [Taxele implicite pentru servicii](taxe-servicii.md)
- [Jurnale de TVA: vânzări și cumpărări](jurnale-de-tva-vanzari-si-cumparari.md)
