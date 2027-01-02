# Linii adăugate automat la vânzare: garanții, ambalaje, paleți

Unele produse se vând mereu cu o garanție, un ambalaj, un montaj sau un palet, iar Odoo adaugă singur această linie.

Articolul este pentru cel care administrează produsele, pentru vânzător, pentru casier și pentru operatorul de facturare.

Există două reguli diferite:

- **Linie suplimentară:** un produs cere un al doilea produs (pașii 1-4);
- **Paletizare:** o cantitate umple un palet (pașii 5-8).

:::{important}
Odoo ia taxa și contul de pe produsul adăugat. Stabiliți-le cu contabilul înainte de prima vânzare:

- Garanția SGR nu intră în sfera TVA. Puneți-o pe linie separată, fără TVA și în afara conturilor de venituri.
- Paleții și ambalajele facturate au TVA. Cele date cu garanție bănească, fără facturare, au alt regim.
:::

## Înainte de a începe

- Aveți nevoie de dreptul de a modifica produse și de dreptul de utilizator în **Vânzări**, necesar și pentru raportul paleților.
- Creați produsul care se adaugă: garanția, ambalajul, serviciul sau paletul. Completați prețul și taxa lui.
- Alegeți tipul **Serviciu** dacă linia suplimentară se livrează și se facturează odată cu produsul principal.

## 1. Legați produsul suplimentar de produsul principal

- Deschideți **Vânzări → Produse → Produse** și deschideți produsul principal.
- Deschideți pagina **Vânzări**, grupul **Linie suplimentară**.
- Selectați **Produs suplimentar**.
- Completați **Procent suplimentar** și **Cantitate suplimentară**. Salvați.

**Cantitate suplimentară** spune câte bucăți se adaugă pe unitate vândută, de exemplu 6 la un bax de sticle. Valoarea 0 se consideră 1.

**Procent suplimentar** calculează prețul din prețul produsului principal. Cu 0, linia ia prețul produsului suplimentar, din lista de prețuri a clientului.

![Pagina Vânzări a unei centrale termice: produsul suplimentar este serviciul de montaj, cu procentul 10 și cantitatea 1](images/lin_01_produs_linie_suplimentara.png)

## 2. Vindeți produsul într-o ofertă

- Deschideți **Vânzări → Comenzi → Oferte** și apăsați **Nou(ă)**.
- Selectați clientul și adăugați produsul principal cu cantitatea dorită.

Odoo adaugă sub produs linia suplimentară, cu cantitatea și prețul calculate. Dacă ștergeți linia principală, Odoo șterge și linia suplimentară.

Linia apare și când adăugați produsul din **Catalog** sau când alegeți un șablon de ofertă care conține produsul. Comenzile importate sau create prin integrare nu primesc linia.

Odoo convertește unitatea produsului principal: 20 de baxuri de 12 dau 240 de bucăți.

![Ofertă cu două centrale termice și linia de montaj adăugată dedesubt: 2 bucăți la 450,00 lei](images/lin_02_oferta_linie_adaugata.png)

## 3. Schimbați prețul liniei suplimentare

- Modificați **Preț unitar** direct pe linia suplimentară. Salvați.

Prețul introdus rămâne, iar cantitatea urmează produsul principal. Dacă vreți din nou prețul calculat, ștergeți linia suplimentară. Odoo o creează din nou imediat, cu prețul calculat.

![Ofertă cu linia de montaj la prețul modificat manual, 300,00 lei, pentru 3 bucăți](images/lin_03_pret_modificat.png)

### După confirmarea comenzii

Comanda confirmată păstrează produsul suplimentar și cantitatea pe unitate de la confirmare, chiar dacă le schimbați apoi pe produs. Un **Procent suplimentar** nou se aplică însă la următoarea modificare a comenzii, cu excepția prețului introdus manual.

Dacă schimbați produsul liniei principale, linia suplimentară veche rămâne pe comandă cu cantitatea 0.

## 4. Livrați și facturați

Linia suplimentară de tip **Serviciu** se livrează și se facturează în același raport cu linia principală.

După un retur al mărfii facturate, nota de credit conține și linia suplimentară pentru cantitatea returnată.

La garanția SGR, păstrați în nota de credit doar garanția ambalajelor întoarse odată cu marfa. Returnarea ambalajelor goale este altă operațiune.

Un produs suplimentar de tip bun își păstrează propria livrare și propria regulă de facturare.

![Comandă confirmată cu 20 de baxuri, din care 5 livrate: linia de garanție, fără taxă în acest exemplu, are 60 de bucăți livrate și facturate](images/lin_04_livrare_partiala.png)

### În magazinul online

Coșul adaugă și actualizează linia suplimentară, iar dacă clientul o șterge, linia apare din nou.

### La casă (Punct de vânzare)

Pentru casă aveți nevoie de extensia pentru Punct de vânzare. Pe produsul suplimentar, bifați **Punct de vânzare** și verificați că este vandabil. Dacă o casă este limitată la anumite categorii, puneți produsul într-una dintre ele. Reîncărcați casa deschisă.

La casă **Procent suplimentar** nu se aplică, deci setați prețul dorit pe produsul suplimentar.

Casierul adaugă doar produsul principal. Dacă mai multe produse cer același articol, apare o singură linie cu totalul.

După adăugare, linia produsului principal rămâne selectată. Cantitatea tastată se aplică produsului principal, iar linia suplimentară se recalculează.

![Casa cu 3 sticle de apă și o sticlă de suc: o singură linie de garanție, cu cantitatea 4](images/lin_05_casa_cantitate.png)

Pentru retur:

- Apăsați **Comenzi**, selectați filtrul **Plătit** și deschideți bonul.
- Selectați produsul și introduceți cantitatea returnată. Apăsați **Retur**.

Casa completează cantitatea liniei suplimentare, dar un retur neîncasat cu aceeași linie trebuie finalizat întâi.

:::{important}
Returul nu se înregistrează pe casa de marcat fiscală. Întocmiți documentele de retur stabilite cu contabilul.
:::

![Retur de pe un bon plătit: o sticlă de apă de returnat și o garanție completată automat](images/lin_06_casa_retur.png)

## 5. Marcați categoria paleților

- Deschideți **Inventar → Configurare → Produse → Categorii de produse**.
- Deschideți categoria paleților și bifați **Palet**. Salvați.

Bifa spune raportului de pe factură care produse sunt paleți, dar nu adaugă paleți pe comenzi.

![Categoria de produse Paleți, cu bifa Palet activă](images/lin_07_categorie_palet.png)

## 6. Completați paletizarea pe produs

- Deschideți produsul vândut pe palet, pagina **Inventar**, secțiunea **Paletizare**.
- Selectați **Produs palet**.
- Completați **Cantitate minimă palet**, adică bucățile de pe un palet. Salvați.

**Preț palet** este orientativ: bucățile de pe palet plus paletul, la prețul de vânzare, fără taxe și fără lista de prețuri.

![Produsul cărămidă plină: produsul palet, 100 de bucăți pe palet și prețul paletului complet, 295,00](images/lin_08_produs_paletizare.png)

## 7. Faceți oferta cu paleți

- Creați o ofertă și adăugați produsul cu cantitatea dorită, de exemplu 250.

Odoo adaugă linia de palet doar pentru paleții plini: 250 la 100 pe palet dau 2 paleți.

Produsele care folosesc același palet se adună. De exemplu, 60 și 60, la 100 pe palet, dau un palet.

Paleții se adaugă în formularul comenzii. La adăugarea din **Catalog**, linia de palet nu apare; modificați apoi o linie în formular și verificați paleții.

:::{important}
Introduceți cantitatea în unitatea de măsură a produsului. Odoo nu convertește baxurile sau duzinele la calculul paleților.
:::

Odoo rescrie cantitatea de pe linia de palet la fiecare modificare a liniilor. Deci păstrați o singură linie pentru fiecare palet.

![Ofertă cu 250 de cărămizi și linia Palet EURO cu cantitatea 2](images/lin_09_oferta_paleti.png)

## 8. Verificați paleții clientului

- Deschideți **Facturare → Clienți → Facturi** și deschideți o factură a clientului.
- Apăsați butonul **Afișează starea paleților**.

![Factură de client cu butonul Afișează starea paleților în partea de sus](images/lin_10_factura_buton_paleti.png)

Odoo deschide **Analiza vânzări**, cu paleții din toate comenzile confirmate ale clientului. Coloanele sunt **Cant. livrată**, **Cant. facturată** și **Preț unitar**.

![Tabel pivot cu Palet EURO: 3 livrați, 1 facturat, preț unitar 45,00 lei](images/lin_11_situatie_paleti.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Linia suplimentară nu apare în ofertă | Verificați **Produs suplimentar** pe produsul principal. |
| Comanda importată nu are linia suplimentară sau paleții, ori comanda din **Catalog** nu are paleții | Deschideți comanda, modificați o linie și verificați rezultatul. |
| O reducere sau pragul de livrare gratuită include și garanția | Linia suplimentară este o linie obișnuită. Verificați prețul și reducerea ei înainte de trimitere. |
| Linia suplimentară are preț 0 | Completați prețul produsului suplimentar sau un procent. |
| Linia suplimentară nu apare la casă | Verificați bifa **Punct de vânzare** și categoria produsului. Apoi reîncărcați casa. |
| Cantitatea scade sub un palet | Ștergeți din ofertă linia de palet, rămasă cu cantitatea 0. |
| Ștergeți ultimul produs paletizat | Linia automată de palet dispare sau, pe o comandă confirmată, rămâne cu 0. |
| Factura are altă adresă de facturare și raportul este gol | Deschideți **Vânzări → Raportare → Vânzări** și filtrați pe client. |
| Magazinul online trebuie să adauge paleți | Cereți extensia de paleți pentru magazinul online. |
