# Vânzarea cu factură la casă

Un client firmă poate primi factura direct din punctul de vânzare, fără să treacă pe la birou. Odoo o emite la validarea plății, cu datele de pe fișa clientului, în timp ce bonul fiscal iese la casa de marcat.

## Înainte de a începe

- Casa este deschisă și puteți vinde.
- Jurnalul pentru facturi este ales în setările punctului de vânzare.
- Clientul v-a dat codul fiscal al firmei, după care o căutați în Odoo.

## 1. Adăugați produsele și clientul

- Adăugați produsele pe comandă, ca la orice vânzare, apoi apăsați **Client**.
- Căutați firma după codul fiscal ①, deoarece denumirea poate fi scrisă în mai multe feluri.
- Alegeți firma din listă ②.

![Fereastra de alegere a clientului, cu firma găsită după codul fiscal](images/fac_01_client.png)

Dacă firma nu există, apăsați **Creează** și completați codul fiscal, denumirea și adresa completă, așa cum trebuie să apară pe factură.

:::{important}
Verificați firma înainte de plată. Factura se emite pe clientul ales, iar după validare el nu se mai poate schimba de la casă.
:::

## 2. Încasați cu factură

- Apăsați **Plată** și verificați încă o dată clientul afișat ①.
- Alegeți metoda prin care plătește clientul ②.
- Verificați că **Factură** este bifată ③. Când clientul este o firmă, Odoo o bifează singur.
- Apăsați **Validează** ④ pentru a emite factura și bonul.

![Ecranul de plată cu firma aleasă, plata cu cardul și opțiunea Factură bifată](images/fac_02_plata.png)

Odoo emite factura odată cu validarea. Dacă vreți ca documentul PDF să se descarce singur la casă, administratorul bifează **Descarcă factura** în setări, secțiunea **Contabilitate**. Bonul fiscal pleacă la casa de marcat, ca la orice vânzare.

:::{important}
De la o firmă încasați în numerar cel mult 5.000 lei pe zi, iar la magazinele cash and carry cel mult 10.000 lei. Nu împărțiți o factură mai mare în mai multe încasări în numerar.
:::

## 3. Verificați factura

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și alegeți comanda clientului.
- Verificați starea comenzii ①, apoi apăsați butonul **Factură** ② pentru a deschide documentul.

![Comanda facturată, cu starea Plătit și butonul Factură](images/fac_03_comanda.png)

- Pe factură, verificați clientul și codul fiscal ①. Starea trebuie să fie **Postat** ②, iar factura să apară **În plată** sau **Plătit**.
- Apăsați **Trimite** pentru a trimite factura în e-Factura, în cel mult 5 zile lucrătoare.

![Factura emisă din punctul de vânzare, cu clientul și starea](images/fac_04_factura.png)

## 4. Facturați ulterior o comandă

Folosiți acest pas când clientul cere factura după ce a primit bonul. Factura se emite din aceeași comandă, fără o vânzare nouă.

- Deschideți comanda din **Punct de vânzare → Comenzi → Comenzi** și completați **Client**, dacă lipsește.
- Apăsați **Factură** ① pentru a emite documentul.

![Comanda fără factură, cu butonul Factură](images/fac_05_ulterior.png)

- Verificați că factura arată numărul bonului și data vânzării. Dacă lipsesc, adăugați-le ca mențiune, deoarece data vânzării este obligatorie pe factură.
- Păstrați bonul inițial lângă factură și nu emiteți un bon nou, deoarece vânzarea este deja înregistrată.

Factura primește data la care o emiteți, chiar dacă vânzarea este din altă zi. Dacă vânzarea este deja în nota contabilă comună, Odoo o stornează separat, la data facturii. Nota inițială nu se schimbă, iar TVA-ul rămâne în luna vânzării.

:::{warning}
Emiteți factura cel târziu în ziua 15 a lunii următoare vânzării. Dacă termenul a trecut, anunțați contabilul.
:::

Puteți face aceeași operațiune și la casă: apăsați **Comenzi**, alegeți filtrul **Plătit**, selectați comanda și apăsați **Factură**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Firma a fost aleasă greșit | Anunțați contabilul. Factura se corectează cu o notă de credit, apoi se emite din nou pe firma potrivită. |
| Clientul cere doar codul fiscal pe bon | Porniți **Tipărește codul fiscal al clientului pe bon** din [configurare](bon-pos-configurare.md) și alegeți clientul înainte de plată. Peste 100 de euro cu TVA, emiteți factură. |
| Produsele au taxare inversă | Factura este obligatorie (vedeți [Taxarea inversă la vânzarea din magazin](../contabilitate/taxare-inversa.md)). |
| Vindeți din comandă de vânzare, nu din punctul de vânzare | Urmați pașii din [Vânzarea din magazin cu factură și bon fiscal](vanzarea-din-magazin-cu-factura-si-bon-fiscal.md). |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Retururi în magazin](retururi-pos.md)

**Proces:** PS007
