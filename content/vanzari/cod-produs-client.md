# Codul produsului la client

Mulți clienți au propriul cod și propria denumire pentru produsele dumneavoastră. Dacă le salvați în Odoo, ele apar automat pe oferte și pe facturi, astfel încât clientul recunoaște mai ușor produsele.

## Înainte de a începe

- Funcția pentru referințe de client este instalată în baza dumneavoastră.
- Aveți de la client lista cu codurile și denumirile lui.

## 1. Adăugați codul pe produs

- Deschideți fișa produsului, pagina **Vânzări**.
- În secțiunea **Referințe client**, apăsați **Adaugă o linie** și selectați clientul.
- Completați **Cod produs la client** ① și **Denumire produs la client** ②.

![Secțiunea Referințe client, cu codurile a doi clienți pentru același scaun](images/cod_01_produs.png)

Același produs poate avea câte un cod pentru fiecare client. Dacă un cod este valabil numai o perioadă, completați **Dată început** și **Dată sfârșit**.

## 2. Verificați toate codurile

- Deschideți **Vânzări → Produse → Referințe client**.

![Lista codurilor de client, pentru toate produsele](images/cod_03_lista.png)

Lista este utilă când clientul vă trimite coduri noi pentru mai multe produse. Puteți adăuga direct de aici, cu **Nou(ă)**, sau puteți importa un fișier.

## 3. Creați oferta

- Creați oferta pentru client și adăugați produsul, ca de obicei.

Odoo pune codul și denumirea clientului în descrierea liniei. Denumirea dumneavoastră rămâne vizibilă în coloana **Produs**.

![Oferta pentru depozitul clientului, cu codul și denumirea lui pe linie](images/cod_02_oferta.png)

În exemplu, oferta este făcută pentru un depozit al clientului, dar Odoo folosește codul salvat pe firma lui. Nu trebuie să introduceți codul pentru fiecare adresă.

## 4. Verificați factura

Factura creată din comandă păstrează descrierea de pe linie, deci clientul vede aceleași coduri și la plată.

![Factura clientului, cu codul și denumirea lui pe linie ①](images/cod_04_factura.png)

Transferul de livrare folosește denumirea dumneavoastră, deoarece este documentul după care lucrează depozitul. Dacă clientul cere codul lui și pe aviz, vorbiți cu echipa de implementare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Codul nu apare pe ofertă. | Verificați clientul și perioada de valabilitate a codului. |
| Ați adăugat codul după ce ați creat oferta. | Ștergeți linia și adăugați produsul din nou, pentru ca Odoo să refacă descrierea. |
| Clientul schimbă codul. | Completați **Dată sfârșit** pe linia veche și adăugați una nouă. |

## Articole conexe

- [Formular de ofertă](formular-de-oferta.md)

**Proces:** VZ018
