# Reconcilierea cu decontul precompletat e-TVA

ANAF întocmește pentru fiecare perioadă un decont de TVA precompletat, din datele pe care le are deja: RO e-Factura, e-Transport, SAF-T, casele de marcat, vama și declarațiile D390 și D394. Îl primiți în SPV și îl comparați cu decontul pe care l-ați depus. Dacă o sumă diferă, ori lipsește ceva din contabilitate, ori există o explicație pe care este bine să o aveți scrisă.

Odoo citește fișierul precompletat, îl pune rând cu rând lângă D300 calculat din contabilitate și arată diferențele importante. Ecranul este un instrument de control: nu creează note contabile, nu modifică D300 și nu trimite nimic la ANAF.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- [Decontul D300](decontul-de-tva-d300-generare-verificare-si-depunere.md) al perioadei este depus, iar perioada este blocată.
- Ați descărcat din SPV decontul precompletat al aceleiași perioade, ca fișier XML. Un PDF nu se poate importa.

ANAF transmite decontul precompletat după termenul D300: până la data de 5 inclusiv a lunii următoare acestui termen. Pentru noiembrie 2026, D300 se depune până la 21 decembrie 2026, iar decontul precompletat vine până la 5 ianuarie 2027. Nu amânați D300 ca să îl așteptați. Ce descoperiți la comparație se corectează într-un decont următor.

Exemplul de mai jos este pentru noiembrie 2026. Firma are vânzări de 15.000 lei, o achiziție intracomunitară de 2.000 euro și facturi de la furnizori din România.

## 1. Verificați pragurile

Pragurile separă diferențele mici de cele care cer o explicație. Le stabiliți o singură dată pe companie.

- Deschideți **Contabilitate → Configurare → Setări**, la **Praguri reconciliere e-TVA**.
- Verificați **Prag valoric diferență e-TVA** ① și **Prag procentual diferență e-TVA (%)** ②.
- Dacă le-ați modificat, apăsați **Salvează**.

![Pragurile de reconciliere: 1.000 lei și 20%](images/etv_01_praguri.png)

O diferență devine eroare critică numai dacă depășește **ambele** praguri. La valorile implicite, de 1.000 lei și 20%, o diferență de 1.500 lei la o bază de 12.500 lei rămâne avertisment, deoarece reprezintă doar 12%. Procentul se calculează față de cea mai mare dintre cele două valori. Odoo verifică și baza, și TVA, apoi păstrează rezultatul mai grav. Pragurile sunt un reper intern, nu o limită legală.

## 2. Importați fișierul

- Deschideți **Contabilitate → Raportare → e-TVA → Reconciliere decont precompletat** și apăsați **Nou(ă)**.
- Completați **Perioadă de la** ① și **Perioadă până la** ② cu perioada decontului.
- Încărcați fișierul în **Fișier e-TVA (XML ANAF)** ③.
- Apăsați **Importă fișierul** ④.

![Reconciliere nouă pentru noiembrie 2026, cu fișierul încărcat](images/etv_02_import.png)

:::{important}
Odoo nu compară perioada și codul fiscal din fișier cu cele de pe ecran. Verificați că fișierul este al firmei dumneavoastră și al lunii alese, altfel toate rândurile vor arăta diferențe.
:::

## 3. Comparați cu D300

- Apăsați **Reconciliază cu D300** ④.
- Citiți **Erori critice** ① și **Erori critice nejustificate** ②.
- Căutați primul rând roșu, aici rd. 24 ③.

![Comparația pe rânduri: șapte erori critice, prima la rd. 24](images/etv_03_reconciliere.png)

Coloanele **Bază ANAF** și **TVA ANAF** vin din fișier. **Bază internă** și **TVA internă** vin din D300 calculat de Odoo pentru aceeași perioadă. Diferența este suma ANAF minus suma din Odoo: o valoare pozitivă înseamnă că ANAF are mai mult decât aveți în contabilitate.

:::{important}
Comparați denumirea rândului, nu numai numărul. Formularul precompletat are altă numerotare decât D300 de la rd. 26: totalul TVA deductibile este la rd. 31, nu la rd. 30, iar regularizările la rd. 34, nu la rd. 33. Odoo afișează numerele și denumirile din D300. Verificați că suma din **TVA ANAF** este cea de pe rândul cu aceeași denumire din decontul primit. Dacă nu este, nu folosiți comparația pentru acel rând și semnalați situația consultantului Odoo.
:::

Derulați tabelul spre dreapta pentru diferența de bază ①, diferența de TVA ② și **Severitate** ③.

![Diferențele și severitatea fiecărui rând](images/etv_04_severitate.png)

| Severitate | Ce înseamnă |
|---|---|
| **Coincide** | Sumele sunt egale sau diferă cu mai puțin de 1 leu, din rotunjire. |
| **Avertisment** | Diferența este de cel puțin 1 leu, dar nu depășește ambele praguri. |
| **Eroare critică** | Diferența depășește ambele praguri. |

Începeți cu rândurile de operațiuni, nu cu totalurile. Rândurile 30, 31, 35, 37, 40 și 44 adună sau preiau rândurile de deasupra, deci o singură cauză le înroșește pe toate. În exemplu, din șapte erori critice, numai rd. 24 trebuie cercetat.

## 4. Găsiți cauza diferențelor

La rd. 24, ANAF are baza 12.500 lei, iar Odoo are 6.000 lei. Deschideți [jurnalul de TVA de cumpărări](jurnale-de-tva-vanzari-si-cumparari.md) și comparați-l cu facturile din [Mesaje SPV](mesaje-spv.md). Diferența de 6.500 lei are două explicații:

- factura DEL-0093, de 5.000 lei și TVA 1.050 lei, este în SPV, dar nu a fost înregistrată în Odoo;
- factura GAM-0217, de 1.500 lei și TVA 315 lei, vine de la un furnizor cu TVA la încasare și nu este plătită.

Prima este o lipsă care se corectează în perioada curentă. A doua este corectă în Odoo și se explică.

| Cauza | Cum o recunoașteți | Ce faceți |
|---|---|---|
| Factură neînregistrată | Apare în SPV, dar nu în jurnalul de cumpărări. | Înregistrați-o în perioada curentă, după pasul 5. |
| [TVA la încasare](tva-incasare.md) | Factura este în jurnal, cu suma în **TVA neexigibilă (TVA la încasare)**. | Nu modificați factura. Notați că TVA se deduce la plată sau se colectează la încasare. |
| Curs valutar | Diferențe mici la achizițiile în valută, pe ambele părți ale taxării inverse. | Verificați data și cursul facturii. Dacă sunt corecte, notați cele două cursuri. |
| Perioadă diferită | Factura este emisă la sfârșitul unei luni și înregistrată în următoarea. | Verificați data contabilă și perioada în care aveți dreptul de deducere, apoi notați decontul în care apare. |
| Factură înregistrată de două ori | TVA internă este mai mare decât TVA ANAF. | Stornați dublura în perioada curentă, după pasul 3 din [Corelarea declarațiilor fiscale](audit-declaratii.md#3-anulați-duplicatul). |

În exemplu, rândurile 5, 5.1, 19, 20 și 20.1 diferă cu 20 lei la bază și 4 lei la TVA. Fișierul folosește cursul 5,10, iar factura din Odoo cursul 5,09.

Nu modificați un document corect numai pentru a ajunge la suma din decontul precompletat. Acesta poate fi incomplet, fiindcă nu toate operațiunile se raportează la ANAF.

## 5. Înregistrați factura omisă în perioada curentă

Decontul pe noiembrie este depus, deci factura DEL-0093 nu mai intră în el. TVA se deduce în decembrie, la rândul de regularizări.

- Înregistrați factura din [Mesaje SPV](gestionare-facturi-furnizori-prin-mesaje-spv.md) și păstrați în **Data facturii** data din document, 24 noiembrie 2026.
- Dacă ați primit factura la timp și ați omis-o, alegeți pe linie taxa **21% REG D** sau **11% REG D** în locul taxei obișnuite.
- Confirmați factura și verificați **Dată contabilă**. Perioada noiembrie este blocată, deci Odoo a mutat data la 31 decembrie 2026.
- Deschideți D300 pe decembrie și verificați rd. 33 ①: baza 5.000 lei și TVA 1.050 lei.

![Decontul pe decembrie 2026, cu factura omisă la rd. 33](images/etv_05_regularizare.png)

Pentru o factură primită după perioada ei, vedeți [cazurile speciale ale decontului D300](decontul-de-tva-d300-generare-verificare-si-depunere.md#cazuri-speciale).

## 6. Scrieți explicațiile și păstrați raportul

Diferența din noiembrie rămâne, fiindcă decontul acelei luni nu s-a schimbat. Dacă apăsați din nou **Reconciliază cu D300**, rd. 24 arată tot 6.000 lei, iar **Erori critice nejustificate** arată tot 7 ①. Este rezultatul corect, pe care îl explicați.

- Scrieți explicațiile în câmpul de observații de sub tabel ②: numărul facturii, suma, motivul și decontul în care apare corecția.
- Apăsați **Tipărește raport** ③ și păstrați PDF-ul la dosarul decontului.

![Reconcilierea pe noiembrie, cu erorile critice rămase și explicațiile sub tabel](images/etv_06_explicatii.png)

Raportul tipărit cuprinde rândurile și severitatea lor, dar nu și observațiile. Păstrați explicațiile și separat, lângă PDF.

:::{important}
Cât timp există erori critice, lăsați reconcilierea în starea **Reconciliat**. Butonul **Marchează justificat** cere o justificare pe fiecare rând critic, iar coloana **Justificare diferență** nu se poate completa din acest ecran. Nu măriți pragurile doar pentru ca erorile să dispară.
:::

Dacă reconcilierea are numai avertismente, apăsați **Marchează justificat**, apoi **Închide**. Starea devine **Închis**.

## 7. Notați concluzia în declarația perioadei

Declarația D300 a lunii are și o verificare pentru e-TVA, care nu citește rezultatul reconcilierii.

- Deschideți **Contabilitate → Contabilitate → Închidere → Declarații fiscale**.
- Apăsați pe titlul declarației **D300** a lunii. Dacă nu o vedeți, scoateți filtrul **De făcut**.
- La **Reconciliere e-TVA (decont precompletat)**, scrieți concluzia în notă ①.

![Verificarea e-TVA din declarația validată, cu nota completată](images/etv_07_verificare.png)

Rezultatul ② nu se mai poate schimba după ce ați apăsat **Validează** pe declarație, deci rămâne **De revizuit**. Nu resetați declarația numai pentru a-l modifica.

Mesajul roșu din reconciliere și textul verificării, ambele în engleză, spun că depunerea este blocată. În realitate, Odoo nu blochează validarea declarației.

## Dacă primiți un document de la ANAF

Obligația de a răspunde la notificarea de conformare RO e-TVA a fost eliminată de la 1 ianuarie 2026, iar notificarea a fost abrogată în martie 2026. Decontul precompletat se transmite în continuare și trebuie verificat. Dacă primiți alt document de la ANAF, respectați temeiul și termenul scrise în el.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Încărcați mai întâi fișierul e-TVA primit de la ANAF.” | Încărcați fișierul XML, apoi apăsați din nou **Importă fișierul**. |
| Apare mesajul „Nu am găsit valori D300…”. | Fișierul nu are structura decontului de TVA. Verificați că ați descărcat decontul precompletat, nu recipisa sau alt document. |
| Ați încărcat fișierul altei luni. | Apăsați **Resetează**, corectați perioada sau fișierul și reluați importul. |
| Toate rândurile au zero în coloanele interne. | Verificați perioada și starea facturilor. Ciornele nu intră în D300. |
| ANAF nu are date pe un rând, iar dumneavoastră aveți. | Verificați dacă operațiunea se raportează la ANAF. Păstrați documentul justificativ și notați explicația. |
| Factura era corect în jurnal, dar suma a fost preluată greșit în decont. | Puteți cere la ANAF corectarea erorii materiale din decont. Procedura nu se aplică facturilor neînregistrate. |
| Ați modificat un document după reconciliere. | Apăsați din nou **Reconciliază cu D300**. Valorile de pe ecran nu se actualizează singure. |

## Articole conexe

- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Jurnale de TVA: vânzări și cumpărări](jurnale-de-tva-vanzari-si-cumparari.md)
- [Corelarea declarațiilor fiscale](audit-declaratii.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
