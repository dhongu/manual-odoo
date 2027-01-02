# Campanii de reduceri pe site

O campanie grupează reducerile cu o perioadă comună, cum ar fi Black Friday sau reducerile de iarnă. Împărțiți campania în etape, alegeți produsele, iar Odoo scrie singur în lista de prețuri regulile cu data de început și de sfârșit. Prețurile pornesc și se opresc fără să le schimbați de mână.

Prețul tăiat este cel mai mic preț din cele 30 de zile dinaintea începutului campaniei, pentru toate etapele. Astfel, o reducere care crește de la o etapă la alta păstrează același reper. Calculul este explicat în [Reducerile de preț și prețul de referință](reduceri.md).

## Înainte de a începe

- Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.
- Opțiunea **Liste de prețuri** este activă în setările **Vânzări**.
- Lista magazinului are urmărirea istoricului pornită de cel puțin 30 de zile.
- Aveți drepturi de editor al site-ului și acces la **Vânzări**.
- Produsele au completat **Cost**, dacă vreți controlul marjei.

## 1. Creați campania și etapele

Deschideți **Pagină web → Comerț electronic → Produse → Campanii** și apăsați **Nou(ă)**. Completați numele, **Temă** ① și **Text panglică** ②. Tema schimbă aspectul site-ului cât rulează campania; temele se editează în **Pagină web → Configurare → Teme campanii**. **Liste de prețuri** se completează cu listele site-ului.

În pagina **Etape** ③ adăugați pentru fiecare etapă **Nume**, **Început**, **Sfârșit** și **Textul barei de sus**. Etapele nu se pot suprapune. În exemplu, „Runda 1” ține din 2 până în 10 ianuarie, iar „Ultimele zile” din 11 până în 17 ianuarie.

![Campania în ciornă, cu tema, panglica și două etape](images/cmp_01_etape.png)

## 2. Adăugați produsele și verificați prețurile

În pagina **Produse** alegeți pe fiecare linie **Aplică pe**, produsul, **Tip preț** și **Reducere (%)**. Coloana **Etape**, ascunsă implicit, limitează o linie la anumite etape. Lăsată goală, linia se aplică în toate.

Fierbătorul are două linii, 20% în prima rundă și 35% în ultima. Prăjitorul are o linie de 25% pentru toată campania. Înainte de programare, verificați:

- **Preț de referință** ①: la fierbător, 135 de lei, deși prețul de vânzare este 150 de lei;
- **Reducere reală (%)** ②: 11,1 la reducerea de 20% și 27,8 la cea de 35%;
- **Marjă (%)**: sub **Marjă minimă (%)**, linia apare cu roșu.

Apoi apăsați **Programează** ③. Cu **Regula marjei** pe **Avertizează**, produsele sub marjă sunt scrise în istoricul campaniei. Cu **Blochează**, programarea se oprește.

![Produsele campaniei, cu prețul de referință și reducerea reală](images/cmp_02_produse.png)

## 3. Urmăriți starea și regulile

Campania trece în **Programată** până la prima etapă, apoi în **În desfășurare** ① și, la final, în **Încheiată**. În exemplu, prima etapă a început deja, deci campania pornește direct.

Butonul **Reguli listă de prețuri** ② arată regulile scrise. Butonul **Anulează** ③ oprește campania.

![Campania în desfășurare, cu butonul de reguli și butonul Anulează](images/cmp_03_programata.png)

Fiecare linie și etapă dau câte o regulă, cu perioada în **Dată validare**. Nu modificați regulile de mână: se scriu din nou la următoarea programare.

![Cele patru reguli ale campaniei în lista de prețuri](images/cmp_04_reguli.png)

## 4. Verificați site-ul

Ca vizitator, deschideți magazinul. Apar bara de sus cu numărătoarea inversă, panglica, prețul tăiat și insigna cu procentul față de prețul tăiat. Fierbătorul ① costă 145,20 lei în loc de 163,35 lei (-11%). Prăjitorul ② costă 181,50 lei în loc de 242,00 lei (-25%). Sumele includ TVA.

![Magazinul în timpul campaniei](images/cmp_05_magazin.png)

Pagina produsului arată aceleași prețuri ① și aceeași insignă.

![Pagina fierbătorului în campanie](images/cmp_06_produs.png)

În coș, fierbătorul are 145,20 lei, fără preț tăiat, chiar dacă opțiunea **Reduceri** este activă. Comanda păstrează prețul de campanie.

Câmpul **Pagina campaniei**, din prima pagină a formularului, conține adresa de pus în buletine și reclame. Ea arată magazinul filtrat pe produsele etapei. Butonul **Previzualizează pe site** vă arată prima etapă înainte de început; prețurile apar în previzualizare numai după programare.

## 5. Opriți campania

La sfârșitul fiecărei etape, regula expiră și prețul revine. Pentru a opri mai devreme, apăsați **Anulează** și confirmați. Regulile se șterg din lista de prețuri.

Fierbătorul ① revine la 181,50 lei, iar prăjitorul ② la 242,00 lei. Bara de sus, panglica și tema dispar.

![Magazinul după anularea campaniei](images/cmp_07_dupa.png)

**Înapoi la ciornă** scoate tot regulile, ca să puteți modifica și programa din nou. Arhivarea unei campanii programate sau în desfășurare o anulează.

Prețurile de campanie rămân în istoric și coboară reperul pentru următoarele 30 de zile. Dacă după campanie puneți 10% la fierbător, el costă 163,35 lei fără preț tăiat, pentru că s-a vândut mai ieftin recent.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Programarea este refuzată din cauza listelor de prețuri. | Bifați **Liste de prețuri** în setările **Vânzări**. |
| Produsul nu are preț înregistrat înainte de începutul campaniei. | Coloana **Preț de referință** arată prețul de vânzare, iar site-ul nu îl folosește. Site-ul taie un preț mai mic din istoric, dacă există, altfel niciunul, dar panglica rămâne. Scoateți produsul din campanie: un anunț de reducere trebuie să indice prețul anterior. |
| **Reducere reală (%)** este zero sau negativă. | Produsul nu este mai ieftin decât prețul de referință. Scoateți-l din campanie sau măriți reducerea. |
| Istoricul este mai scurt decât 30 de zile. | Afișați coloanele **Preț de referință manual** și **Motiv** și completați-le. Motivul este obligatoriu. Introduceți numai un preț pe care îl puteți dovedi. |
| Lista are deja o regulă pe același produs. | Regula campaniei are prioritate cât ține etapa. |
| Aveți mai multe liste de prețuri. | Verificați câmpul **Liste de prețuri** al campaniei. Reperul se calculează separat pentru fiecare listă. |
| Între două etape rămâne o pauză. | Evitați pauzele. Reperul comun este permis numai când reducerea crește fără întrerupere, în aceeași campanie. După o pauză, prețurile din etapa anterioară intră în calcul, dar Odoo păstrează reperul vechi. Faceți o campanie nouă. |

## Articole conexe

- [Reducerile de preț și prețul de referință](reduceri.md)
- [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md)
- [Adăugare și publicare produse](adaugare-si-publicare-produse.md)
- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
