# Vânzarea cu factură la casă

Clientul firmă primește factura direct din punctul de vânzare. Odoo o emite la validarea plății, pe datele de pe fișa clientului.

## Înainte de a începe

- Casa este deschisă.
- Jurnalul pentru facturi este ales în setările punctului de vânzare.
- Clientul v-a dat codul fiscal al firmei.

## 1. Adăugați produsele și clientul

- Adăugați produsele pe comandă și apăsați **Client**.
- Căutați firma după codul fiscal ①.
- Alegeți firma din listă ②.

![Fereastra de alegere a clientului, cu firma găsită după codul fiscal](images/fac_01_client.png)

Dacă firma nu există, apăsați **Creează** și completați codul fiscal, denumirea și adresa completă.

**Atenție:** verificați firma înainte de plată. Factura se emite pe clientul ales și nu se mai schimbă de la casă.

## 2. Încasați cu factură

- Apăsați **Plată** și verificați clientul ①.
- Alegeți metoda de plată ②.
- Verificați că **Factură** este bifată ③. Pentru o firmă, Odoo o bifează singur.
- Apăsați **Validează** ④.

![Ecranul de plată cu firma aleasă, plata cu cardul și opțiunea Factură bifată](images/fac_02_plata.png)

Odoo emite factura și o descarcă în format PDF. Bonul fiscal pleacă la casa de marcat, ca la orice vânzare.

**Atenție:** de la o firmă încasați în numerar cel mult 5.000 lei pe zi. Nu împărțiți o factură mai mare în mai multe încasări în numerar. Pentru magazinele cash and carry, limita este de 10.000 lei.

## 3. Verificați factura

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și apoi comanda.
- Verificați starea ① și apăsați butonul **Factură** ②.

![Comanda facturată, cu starea Postat și butonul Factură](images/fac_03_comanda.png)

- Verificați clientul și codul fiscal ①. Starea este **Postat** ②, iar factura apare plătită.
- Apăsați **Trimite** ③ pentru a trimite factura în e-Factura, în cel mult 5 zile lucrătoare.

![Factura emisă din punctul de vânzare, cu clientul, starea și butonul Trimite](images/fac_04_factura.png)

## 4. Facturați ulterior o comandă

Folosiți acest pas când clientul cere factura după ce a primit bonul.

- Deschideți comanda din **Punct de vânzare → Comenzi → Comenzi**.
- Completați **Client**, dacă lipsește.
- Apăsați **Factură** ①.

![Comanda fără factură, cu butonul Factură](images/fac_05_ulterior.png)

- Verificați că factura arată numărul bonului și data vânzării. Dacă lipsesc, adăugați-le ca mențiune.
- Păstrați bonul inițial lângă factură și nu emiteți un bon nou.

Cât timp casa este deschisă, factura primește data comenzii. După închidere, primește data de azi.

**Atenție:** emiteți factura cel târziu în ziua 15 a lunii următoare vânzării. După acest termen, anunțați contabilul.

La casă, aceeași operațiune se face din **Comenzi**: alegeți filtrul **Plătit**, comanda și apăsați **Factură**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Firma a fost aleasă greșit | Anunțați contabilul. Factura se corectează cu o notă de credit, apoi se emite din nou. |
| Clientul cere doar codul fiscal pe bon | Vedeți setarea **Tipărește codul fiscal al clientului pe bon** din [configurare](bon-pos-configurare.md). Alegeți clientul înainte de plată. Peste 100 de euro cu TVA, emiteți factură. |
| Produsele au taxare inversă | Factura este obligatorie (vedeți [Taxarea inversă la vânzarea din magazin](../contabilitate/taxare-inversa.md)). |
| Vindeți din comandă de vânzare, nu din punctul de vânzare | Vedeți [Vânzarea din magazin cu factură și bon fiscal](vanzarea-din-magazin-cu-factura-si-bon-fiscal.md). |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Retururi în magazin](retururi-pos.md)

**Proces:** PS007
