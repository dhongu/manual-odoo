# Alimentări și carduri de combustibil

Firma plătește carburantul prin facturi de furnizor, dar responsabilul de flotă are nevoie de litri și de kilometri pe fiecare vehicul. Odoo creează alimentările direct din liniile de factură, primește de la șofer bonul fotografiat și semnalează ce pare greșit. Costul apare la vehicul o singură dată.

În exemplu, furnizorul facturează pe 16 decembrie 2026 carburantul a două vehicule: 34 l pentru B 101 DEM și 40 l pentru B 202 DEM, la 6,00 lei fără TVA. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Vehiculele au **Consum mediu** și **Capacitate rezervor**. Vedeți [Foaia de parcurs a vehiculului](foi-de-parcurs.md).
- Pentru alerte, completați **Manager Parc Auto** pe vehicul.
- Cine confirmă o factură cu vehicul pe linie trebuie să fie și administrator în aplicația **Flotă**.
- Șoferul este setat ca **Șofer** sau **Șofer de rezervă** pe vehicul și are acces de portal.

## 1. Configurați controlul carburantului

Deschideți **Flotă → Configurare → Setări**, secțiunea **Controlul carburantului**.

- La **Conturi de carburant** ① alegeți contul de cheltuieli cu combustibilul (în exemplu, 602200). O linie cu vehicul pe acest cont creează o alimentare. Contul 6022 se folosește pentru carburantul consumat direct; carburantul pus în stoc intră în 3022 și trece pe 6022 la consum.
- La **Responsabil carburant** ② alegeți cine primește alertele vehiculelor fără manager.
- La **Toleranța la consum** lăsați 15% pe ultimele 3 luni ③ și 25% la un plin ④, sau alegeți alte valori.

![Setările Flotei, secțiunea Controlul carburantului](images/alm_01_setari.png)

În **Flotă → Flotă → Date de bază → Carburanți** puteți lega produsele de pe factură de un carburant, în coloana **Produse**. Dacă folosiți conturile de carburant, pasul este opțional.

## 2. Înregistrați cardurile

Deschideți **Flotă → Flotă → Date de bază → Card**. Completați **Serie card** ① (unică) și **Vehicule** ②. Opțional, alegeți **Tip card**.

![Cardul DEMO-CARD-0001 alocat vehiculului B 101 DEM](images/alm_02_card.png)

Cardul se alege pe alimentare. Odoo nu îl citește din factură sau din bon și nu împarte o factură după carduri: vehiculul de pe fiecare linie de factură îl completați dumneavoastră.

## 3. Șoferul trimite bonul

Șoferul deschide portalul, **Bonuri de carburant**, apoi **Bon nou**. Alege **Vehicul** ①, completează **Data și ora** ②, **Kilometraj** ③, **Litri** ④ și **Total plătit** ⑤, cu TVA. Adaugă **Poza bonului** ⑥ și apasă **Trimite** ⑦. Bifa **Plin** rămâne dacă a făcut plinul.

![Formularul de bon al șoferului](images/alm_03_bon.png)

Odoo refuză un kilometraj cu peste 5.000 mai mare decât ultimul cunoscut, o dată din viitor sau un bon fără poză. Șoferul poate corecta bonul până când este legat de o factură sau marcat ca verificat.

Bonul din portal nu creează notă contabilă și nu deduce TVA. Păstrați originalul:

- Bonul permite deducerea dacă are cel mult 100 euro, cu TVA, și codul de TVA al firmei, tipărit de casa de marcat (Codul fiscal, art. 319 alin. (12); HG 1/2016, titlul VII, pct. 69). Altfel, cereți factură.
- Dacă șoferul a plătit, înregistrați [bonul](../contabilitate/inregistrare-plata-bon-fiscal-cu-cui.md) sau [decontul](../contabilitate/decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md).
- Dacă primiți factură pentru aceeași alimentare, înregistrați numai factura.

## 4. Confirmați factura furnizorului

Deschideți **Contabilitate → Furnizori → Facturi**. Dacă lipsesc coloanele **Vehicul** și **Litri de carburant**, activați-le din butonul de opțiuni al liniilor. Pentru fiecare linie de carburant alegeți **Vehicul** ① și taxa ② potrivită vehiculului. Dacă cantitatea liniei nu este în litri, completați **Litri de carburant**. Apoi confirmați factura.

![Factura cu două vehicule: linia B 101 DEM cu TVA integrală, linia B 202 DEM cu TVA deductibilă 50%](images/alm_04_factura.png)

Nota contabilă a facturii, în exemplu, cu B 202 DEM pe taxa **21% ND 50%**:

| Debit | Credit | Suma |
|---|---|---|
| 6022 Cheltuieli privind combustibilul | 401 Furnizori | 444,00 lei |
| 4426 TVA deductibilă | 401 Furnizori | 68,04 lei |
| 6352 (partea de TVA nedeductibilă) | 401 Furnizori | 25,20 lei |

![Elementele de jurnal ale facturii](images/alm_05_nota.png)

Taxa o alegeți dumneavoastră: Odoo nu o schimbă după vehicul și nu o verifică. Regulile de deducere sunt în [TVA deductibil integral, parțial sau nedeductibil](../contabilitate/deductibilitate-tva.md).

La impozitul pe profit, dacă vehiculul nu este folosit exclusiv în activitatea economică, 50% din cheltuieli sunt nedeductibile, inclusiv din TVA-ul nededus (Codul fiscal, art. 25 alin. (3) lit. l)). Pentru B 202 DEM: 50% × (240,00 + 25,20) = 132,60 lei. Amortizarea nu intră în această limită. La microîntreprinderi limita nu contează, deoarece impozitul se aplică pe venituri; limita de TVA rămâne.

## 5. Verificați alimentarea creată

Dacă șoferul trimisese bonul, Odoo îl leagă de linia de factură și rămâne o singură alimentare. Legarea cere același vehicul, aceeași zi și aceeași sumă cu TVA. Pentru o factură care acoperă o perioadă, cere aceeași sumă și aceiași litri, cu cel mult 31 de zile înaintea facturii.

Deschideți **Flotă → Flotă → Alimentări combustibil**. Alimentarea legată are **Sursă** ① „Șofer” și **Element de jurnal** ②. **Cost** ③ este acum valoarea fără TVA din factură (204,00 lei), iar **Suma de pe bon** ④ rămâne 246,84 lei. **Poza bonului** ⑤ rămâne atașată.

![Alimentarea vehiculului B 101 DEM, legată de factură, cu poza bonului](images/alm_06_legata.png)

La B 202 DEM nu există bon, deci alimentarea vine doar din factură, cu data facturii. Completați pe ea **Valoarea kilometrajului**, **Până la plin** și **Card**. Fără kilometraj, consumul nu se poate calcula.

Dacă resetați factura la ciornă, alimentarea din factură dispare, iar bonul șoferului rămâne, cu suma de pe bon. La o nouă confirmare, legătura se reface.

Puteți introduce și manual o alimentare, cu **Nou(ă)**: vehicul, **Dată și oră**, **Litri**, **Preț pe litru** sau **Cost** și kilometraj. Nu introduceți manual un plin care vine și din factură.

## 6. Rezolvați alimentările semnalate

Deschideți **Flotă → Flotă → Alimentări de verificat**. Lista are filtrul **De verificat**; coloana **Motiv** ① spune problema (deplasați lista spre dreapta dacă nu o vedeți).

![Alimentările de verificat și motivele lor](images/alm_07_verificare.png)

| Motiv | Când apare |
|---|---|
| Litri lipsă | Alimentarea nu are litri. |
| Kilometraj mai mic decât la alimentarea anterioară | Kilometrii scad față de plinul precedent. |
| Mai mulți litri decât capacitatea rezervorului | Litrii depășesc capacitatea cu peste 5% (52 l la un rezervor de 45 l). |
| Consum peste medie | Între două plinuri, consumul depășește norma cu toleranța pentru un plin. |
| Șoferul a trimis bonuri nelegate de o factură: posibilă dublură | Factura nu se potrivește cu niciun bon al șoferului. |

Deschideți alimentarea, comparați cu bonul, corectați valoarea greșită sau, dacă este corectă, apăsați **Marchează ca verificat** ②. Avertismentul ① spune motivul.

![O alimentare cu avertisment și butonul Marchează ca verificat](images/alm_08_motiv.png)

La o posibilă dublură, verificați bonul: șoferul îl corectează în portal, iar Odoo îl leagă de factură la salvare. În exemplu, un bon de 180,00 lei corectat la 181,50 lei s-a legat imediat.

Două alimentări manuale identice **nu** sunt semnalate. Verificați dublurile manuale din lista alimentărilor.

## 7. Urmăriți alertele de consum

Zilnic, Odoo compară consumul ultimelor 3 luni încheiate cu **Consum mediu**. Dacă abaterea depășește toleranța, managerul vehiculului primește o activitate, o singură dată pentru perioada respectivă.

Deschideți vehiculul, fila **Consum**. Pentru B 202 DEM, plinurile din 14 noiembrie (45 l) și 16 decembrie (40 l), raportate la cei 1.000 km parcurși de la citirea din 15 octombrie, dau **Consum în ultimele 3 luni** ① 8,50 l/100 km, adică **Abatere față de medie** ② 30,77% față de norma de 6,5. Activitatea ③ apare sub fișă.

![Alerta de consum pentru vehiculul B 202 DEM](images/alm_09_alerta.png)

Alerta este de control intern; cauza depășirii o justificați separat. Consumul rămâne gol sub 300 km în perioadă sau dacă o alimentare nu are litri.

## Rapoarte

- **Flotă → Flotă → Alimentări combustibil**: litri, cost și consum, grupate pe vehicul. Totalurile de grup la **Preț pe litru** și **Consum** adună valorile, deci nu sunt medii.
- **Flotă → Raportare → Raport distanțe**: costul pe kilometru. Vedeți [Foaia de parcurs](foi-de-parcurs.md).
- **Flotă → Raportare → Costuri**: costurile vehiculelor.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura are o notă de credit integrală. | Alimentarea din factură dispare cu costul ei; bonul rămâne. |
| Nota de credit este parțială. | Alimentarea nu se schimbă. Corectați-o manual. |
| Ați greșit vehiculul pe factura confirmată. | Schimbați vehiculul pe linie; alimentarea trece la vehiculul corect. |
| **Nivel rezervor** depășește capacitatea. | Nivelul scade numai prin cursele din foile de parcurs. |

## Articole conexe

- [Foaia de parcurs a vehiculului](foi-de-parcurs.md)
- [Creare formular de service](creare-formular-de-service.md)
- [TVA deductibil integral, parțial sau nedeductibil](../contabilitate/deductibilitate-tva.md)
