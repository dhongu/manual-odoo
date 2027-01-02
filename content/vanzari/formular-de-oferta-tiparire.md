# Formular de ofertă - tipărire și trimitere

Acest articol descrie ce conține oferta tipărită, cum o tipăriți și cum o trimiteți. Descrie și opțiunile documentului și cele două proforme. Șablonul de ofertă este descris în articolul [Formular de ofertă](formular-de-oferta.md).

## Înainte de a începe

- Aveți o ofertă cu client și cel puțin o linie.
- Pentru setări, aveți drept de administrator al bazei de date.
- Pentru opțiunile românești și proforme, aveți instalat modulul Terrabit pentru oferta și proforma românească.

## 1. Ce conține oferta tipărită

- antetul și subsolul din aspectul documentului companiei;
- blocul **Companie** și blocul **Client**, cu numele, adresa și codul fiscal, dacă este completat;
- adresa de facturare și adresa de livrare, dacă diferă de client;
- titlul **Ofertă #** sau, după confirmare, **Comandă #**, cu numărul documentului;
- data ofertei, data de expirare și persoana de contact;
- tabelul liniilor, cu cantitatea, **Preț unitar**, reducerea, taxele și suma;
- totalurile, termenii și condițiile și nota termenului de plată.

Coloanele pentru descriere și cantitate nu au titlu. Coloanele pentru reducere și taxe apar doar dacă există reduceri sau taxe. Data de expirare apare doar la oferte neconfirmate.

Modulul adaugă implicit numărul liniei, în coloana **No.**, și imaginea produsului. Secțiunile și notele nu primesc număr.

Dacă termenul de plată are exact două linii cu scadențe diferite, sub tabel apar tranșele. Fiecare rând arată **Transa:** și **Valoare:**, calculate de la data ofertei.

![Oferta tipărită, cu blocul clientului, adresa de livrare, coloanele opționale și cele două tranșe](images/of_10_pdf_oferta.png)

## 2. Tipăriți oferta

- Deschideți oferta.
- Apăsați **Descarcă** sau deschideți meniul ⋮ → **Tipăriți** → **Cotație / Comandă**.

![Meniul Tipăriți al ofertei, cu documentele disponibile](images/of_11_meniu_tiparire.png)

Odoo generează PDF-ul. Pe comanda confirmată, butonul **Descarcă** nu mai apare, deci folosiți meniul ⋮.

Antetele și subsolurile alese în ofertă intră în PDF până la confirmarea comenzii.

## 3. Trimiteți oferta

- Apăsați **Previzualizare** dacă vreți să vedeți pagina clientului din portal.
- Apăsați **Trimite**.
- Verificați destinatarul, textul și PDF-ul atașat, apoi trimiteți mesajul.

Oferta trece în starea **Ofertă trimisă**. Dacă oferta folosește un șablon, PDF-ul atașat arată expirarea, produsele și termenii din șablon.

## 4. Configurați documentul

Deschideți **Vânzări → Configurare → Setări**, blocul **Oferte și Comenzi**. Opțiunile se păstrează pe fiecare companie.

| Opțiune | Implicit | Efect pe PDF |
|---|---|---|
| **Counter sale order** | bifată | Coloana **No.** numerotează liniile de produs. |
| **Include imaginea** | bifată | Coloană cu imaginea produsului, înaintea descrierii. Imaginea apare și în portal. |
| **Exclude product name from description** | nebifată | Tipărește doar descrierea liniei. Dacă linia nu are descriere, celula rămâne goală. |
| **Make description smaller** | nebifată | Denumirea produsului apare pe un rând, iar descrierea dedesubt, mai mică. |
| **Show Total Amount with Taxes on SO** | nebifată | Coloanele **Taxes Values** și **Total amount (with taxes)**. |
| **Show Lead Time on SO** | nebifată | Coloana **Lead Time (days)**, dacă o linie are termen de livrare. |

În Odoo, liniile ofertei au coloana **Imagine**, indiferent de opțiune. O puteți ascunde din lista coloanelor.

Etichetele modulului rămân în engleză în setări și în coloanele adăugate.

![Setările Vânzări, blocul Oferte și Comenzi, cu opțiunile de tipărire](images/of_09_setari_tiparire.png)

Pentru termenul de livrare, completați **Termen de livrare** pe produs sau **Termen livrare** pe linia ofertei.

:::{warning}
Odoo are și opțiuni proprii în același bloc. Dacă bifați **Numere de linie** împreună cu **Counter sale order**, liniile se numerotează de două ori. La fel, **Afișează imaginile produselor** împreună cu **Include imaginea** tipărește imaginea de două ori în PDF. Păstrați câte o singură opțiune din fiecare pereche.
:::

## 5. Tipăriți proforma de avans

- Alegeți **Termene plată** pe ofertă.
- Deschideți meniul ⋮ → **Tipăriți** → **Proforma inițială**.

Documentul are titlul **Factura proforma #** și numărul comenzii. Adresa de facturare și adresa de livrare apar dacă diferă de client. Documentul conține:

- linia **Avans … conform comenzii #**, cu procentul sau suma din termenul de plată;
- lista produselor comenzii și **Total comandă:**;
- suma de plată, lângă eticheta **De plată:**.

![Proforma inițială, la un termen de plată 50% și 50%](images/of_12_proforma_initiala.png)

Coloana **Total** din linia de avans arată suma cu TVA. Totalul comenzii apare doar în lista produselor.

Dacă termenul de plată are mai multe linii, Odoo calculează avansul după prima linie. La un termen 30% + 70%, proforma arată 30%.

Fără termen de plată, proforma arată 100% din comandă.

## 6. Tipăriți proforma finală

- Deschideți meniul ⋮ → **Tipăriți** → **Proforma finală**.

Documentul are numărul comenzii urmat de **/2**. Cu modulul Terrabit de plăți pe comenzi, suma este totalul comenzii minus încasarea. Dacă nu există încasare, documentul arată un avans de 100%.

Fără acest modul, suma este totalul comenzii minus prima linie a termenului de plată. Dacă oferta nu are termen de plată, suma este totalul comenzii.

![Proforma finală fără modulul de plăți pe comenzi, la un termen de plată 50% și 50%](images/of_13_proforma_finala.png)

Dacă suma este un rest de plată, linia are textul **Sold … conform comenzii #**.

:::{important}
Fără modulul Terrabit de plăți pe comenzi, documentul presupune că avansul a fost încasat. Verificați încasarea înainte să îl trimiteți.
:::

Proforma nu este factură: nu are număr din seria de facturi, nu se înregistrează în contabilitate și nu înlocuiește factura.

După ce clientul plătește pe baza proformei, emiteți factura de avans cel târziu în ziua de 15 a lunii următoare. TVA se datorează de la încasare.

Proforma nu este documentul standard **Factură PRO FORMA**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu apare nicio imagine. | Verificați **Include imaginea** și imaginea produsului sau a variantei. |
| Nu apar rândurile **Transa**. | Verificați că termenul de plată are exact două linii, cu scadențe diferite. |
| Lipsește coloana de termen de livrare. | Completați termenul de livrare pe cel puțin o linie. |
| Antetele încărcate lipsesc din PDF. | Verificați că documentele sunt alese în ofertă și că ea nu este confirmată. |
