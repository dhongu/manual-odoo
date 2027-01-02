# Generare raport Intrastat

Declarația Intrastat raportează mișcările de bunuri între România și celelalte state din Uniunea Europeană. O depun lunar la Institutul Național de Statistică (INS) firmele care depășesc pragul anual, până pe 15 ale lunii următoare.

Odoo construiește declarația din facturile intracomunitare confirmate și produce fișierul XML. Fișierul îl încărcați dumneavoastră în aplicația INS. Funcțiile INS apar numai dacă sunt instalate și numai pentru o firmă din România. Intrastat nu face note contabile.

## Înainte de a începe

- Firma are completat codul de TVA. Fără el, Odoo refuză exportul.
- Utilizatorul care exportă are un număr de telefon pe contactul său.
- Partenerii intracomunitari au țara și codul de TVA completate.
- În **Contabilitate → Configurare → Setări**, la **Intrastat**, sunt completate **Codul implicit de tranzacție a facturii** și cel **a rambursării**. Alegeți coduri din două cifre, de exemplu 11 la facturi. Completați-le înainte de facturare: facturile deja create nu le preiau.
- Tot în **Setări**, la **Intrastat — Praguri INS România**, ambele praguri sunt **0** sau au valoarea dorită. După o actualizare, verificați-le: o valoare veche, de exemplu 900.000 lei la sosiri, trebuie înlocuită cu **0**.
- Știți dacă firma depune declarația standard sau pe cea extinsă. În 2026, declarația extinsă se cere de la 20.000.000 lei pe an la expedieri și de la 10.000.000 lei pe an la sosiri. Contează valoarea din 2025 sau din 2026. Pentru 2027, verificați pragul pe intrastat.ro.

## 1. Pregătiți produsele

- Deschideți produsul și pagina **Contabilitate**, secțiunea **Intrastat**.
- Completați **Cod Marfă** ① (codul NC8).
- Completați **Masă** ② (netă, în kg, fără ambalaj). Câmpul apare numai după alegerea codului.
- Completați **Țara de Origine** ③.

![Secțiunea Intrastat de pe produs](images/ist_01_produs.png)

Codurile se găsesc în **Contabilitate → Configurare → Facturare → Cod Intrastat**.

Completați produsul **înainte** de facturare. Linia facturii preia țara de origine când este creată.

## 2. Completați livrarea și transportul pe factură

- Pe factură, deschideți **Alte informații**.
- Completați **Incoterm** ① și **Mod Transport Intrastat** ②, înainte de confirmare.

![Câmpurile Incoterm și Mod Transport Intrastat pe factură](images/ist_02_factura.png)

:::{warning}
Modul de transport nu are o valoare implicită în setări, deci îl completați pe fiecare factură. Dacă lipsește, fișierul XML primește codul **5** (trimiteri poștale), fără avertizare la export.
:::

Dacă factura nu are Incoterm, exportul folosește **Incoterm implicit** din setări, dacă este completat.

## 3. Declarația extinsă: completați costul de transport

Dacă firma depune declarația standard, treceți la pasul 4.

Declarația extinsă cuprinde și valoarea statistică, adică valoarea bunurilor la frontiera României. Setarea se face o singură dată:

- Deschideți **Setări → Contabilitate → Intrastat — Praguri INS România**.
- Bifați **Declarație extinsă la expedieri** ①, **Declarație extinsă la sosiri** ② sau pe ambele, după caz.

![Bifele declarației extinse din setări](images/ist_08_setari.png)

Apoi, pe fiecare factură din fluxul bifat:

- În **Alte informații**, verificați **Incoterm** ①.
- Completați **Transport și asigurare Intrastat** ② cu o sumă pozitivă, în lei. O puteți completa și după confirmare.

![Costul de transport pe o factură cu termenul DAP](images/ist_07_cost.png)

Incoterm arată ce cost scrieți și ce face Odoo cu el:

| Incoterm | Expedieri | Sosiri |
|---|---|---|
| EXW, FCA, FAS | adaugă costul până la frontiera României | adaugă costul până la frontiera României |
| FOB | nu cere cost | adaugă costul până la frontiera României |
| CFR, CIF | scade costul de după frontiera României | nu cere cost |
| CPT, CIP, DPU, DAP, DDP | scade costul de după frontiera României | scade costul de pe teritoriul României |

De exemplu, la o expediere DAP de 4.000 lei, cu un cost de 100 lei, valoarea statistică este 3.900 lei. Odoo împarte costul pe liniile facturii, proporțional cu valoarea lor. Dacă factura are bunuri cu coduri NC8 diferite, verificați împărțirea pe fiecare cod.

:::{warning}
Exemplul presupune că transportul este inclus în prețul bunurilor. Dacă transportul este pe o linie separată, Odoo nu îl adaugă la valoarea bunurilor, dar INS îl cere în valoarea facturată. Corectați valorile în aplicația INS. Regula este valabilă și la declarația standard.
:::

## 4. Deschideți raportul

- Mergeți la **Contabilitate → Raportare → Taxe și fiscalitate → Intrastat**.
- Alegeți luna raportată ①.
- Filtrul ② conține direcția, partenerii și modul de afișare.
- La **Raport** ③ rămâne **Intrastat (Bunuri)**.

![Luna, filtrul de direcție și tipul raportului](images/ist_03_raport.png)

INS cere luna în care bunurile au trecut frontiera, iar Odoo alege facturile după data contabilă. Verificați facturile de la începutul și de la sfârșitul lunii. Dacă luna diferă, corectați declarația în aplicația INS.

Opțiunea **Mod extins** schimbă numai coloanele afișate. Ea nu activează declarația extinsă.

Deasupra tabelului, Odoo afișează avertizări pentru datele lipsă, de exemplu codurile de tranzacție sau de marfă. Unele avertizări sunt în engleză. Liniile fără produs nu pot fi raportate.

## 5. Verificați pragul

- Apăsați rotița de lângă titlu și alegeți **Intrastat Threshold**.

Fereastra arată, pe expedieri și pe sosiri, volumul anului, pragul, procentul și starea.

![Fereastra cu pragurile anuale](images/ist_04_prag.png)

Pragul INS este același la expedieri și la sosiri: 1.000.000 lei pentru 2026 și 2.000.000 lei pentru 2027. Odoo îl aplică pe cel al anului verificat, dacă pragurile din setări sunt **0**. Completați o valoare numai dacă vreți alt prag.

Dacă un flux depășește pragul, îl declarați din acea lună până la sfârșitul anului următor. La prima depășire, completați întâi chestionarul pentru furnizorii de date de pe intrastat.ro și trimiteți-l la INS. Volumul nu include produsele fără cod NC8, deci completați întâi codurile.

Dacă un flux a depășit 1.000.000 lei în 2026, îl declarați și în 2027, din ianuarie. Bifați **Declarat Intrastat obligatoriu** în setări. Bifa se aplică la ambele fluxuri și oprește avertizările de prag. Verificați lunar volumul fluxului pe care nu îl declarați.

În fiecare ianuarie, verificați pe intrastat.ro pragurile și versiunea nomenclatorului NC8 și actualizați setările.

## 6. Verificați erorile

- În filtrul modului și partenerilor, bifați o singură direcție, **Expediere** sau **Sosire**.
- Apăsați **Verificare INS**. Repetați pentru cealaltă direcție.

Odoo listează liniile cu date lipsă, de exemplu codul NC8, modul de transport sau termenii de livrare. La declarația extinsă, listează și facturile fără cost de transport. Verificarea este locală și nu trimite nimic la INS.

Coloana **Probleme** ① arată ce lipsește.

![Lista erorilor, cu o linie fără cod NC8](images/ist_05_verificare.png)

- Corectați datele și verificați din nou, până când apare mesajul **Nicio eroare**.

Verificați și coloana **Țara de origine** din raport. Valoarea **QV** arată o linie creată înainte de completarea produsului. Cereți sprijinul consultantului.

## 7. Generați fișierul XML

INS cere câte un fișier pentru fiecare direcție. Fără o direcție aleasă, Odoo refuză exportul.

- În filtrul modului și partenerilor ①, bifați **Expediere** sau **Sosire**.
- Apăsați **XML** ②. Fișierul se descarcă pe calculator.

![Direcția Expediere aleasă și butonul XML](images/ist_06_xml.png)

:::{important}
Exportul nu verifică toate datele lipsă. De exemplu, o linie fără cod NC8 ajunge în fișier. Faceți întâi pasul 6.
:::

## 8. Depuneți declarația

- Repetați exportul pentru cealaltă direcție, dacă o declarați.
- Încărcați fiecare fișier în aplicația INS, în termen.

Pentru lipsă, întârziere sau date greșite, amenda este între 7.500 și 15.000 lei.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul **Alegeți întâi direcția**. | Bifați **Sosire** sau **Expediere**. |
| Ați bifat și **Sosire**, și **Expediere**. | Exportul este refuzat. Lăsați o singură direcție. |
| Perioada are mai mult de o lună. | Alegeți o singură lună. |
| Mesajul **Missing contact person phone number**. | Completați telefonul pe contactul utilizatorului care exportă. |
| Mesajul că firma nu are cod de TVA. | Completați codul în fișa companiei, apoi exportați din nou. |
| Client persoană fizică, fără cod de TVA. | La expedieri se exportă ca partener neidentificat (QV). La o firmă, cereți codul de TVA. |
| Declarați un flux, dar luna nu are mișcări. | Depuneți o declarație nulă în aplicația INS, în același termen. |
| Ați găsit o greșeală după depunere. | Corectați și retransmiteți declarația ca revizuire. |
| Mesajul **Declarația extinsă cere valoarea statistică**. | Completați costul sau Incoterm pe facturile din listă, apoi exportați din nou. |
| Locul de livrare este foarte aproape de frontieră, la circa 50 km. | Bifați **Valoare statistică = valoarea facturii** pe factură, în locul costului. |
| Nu știți costul exact de transport. | Întrebați INS, la intrastat@insse.ro, dacă acceptă o estimare. |
| Câmpul de cost nu apare pe factură. | Verificați bifa din setări, **Țara Intrastat** și Incoterm. La unele termene, costul nu este necesar. |
| **Verificare INS** avertizează că volumul anual atinge pragul declarației extinse. | Verificați obligația pe baza volumului anual, apoi bifați declarația extinsă. Avertizarea nu oprește exportul. |
| Retur fizic de bunuri. | Se declară pe fluxul opus, numai dacă declarați acel flux. Un retur de la client este o sosire. Codul de tranzacție este din grupa 2. |
| Reducere globală acordată ulterior, fără retur. | Nu se declară. Odoo pune factura storno pe fluxul opus: scoateți linia în aplicația INS. |
| Storno pentru o factură greșită. | Nu este o mișcare nouă de bunuri. Verificați dacă declarația inițială trebuie revizuită. |
| Bunuri fără factură, de exemplu pentru prelucrare (lohn) sau transferuri proprii. | Odoo nu le include în declarație și nici în volumul pentru prag. Adăugați-le în aplicația INS, la valoarea totală a bunurilor. |
| Aplicația INS refuză versiunile de nomenclator. | Aliniați versiunile din setări cu cele din aplicația INS. |
| Vreți să comparați cu D390. | Apăsați **Reconciliere D390**, dacă apare. Verificați diferențele înainte de depunere. Avansurile, retururile și facturile din altă lună pot da diferențe normale. |
| Aveți și servicii intracomunitare. | Nu se declară în Intrastat. Apar în D390, după regulile de TVA. |

**Proces:** CB019
