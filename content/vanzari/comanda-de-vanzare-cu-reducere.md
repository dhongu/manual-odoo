# Comandă de vânzare cu reducere

Acest articol descrie cum acordați o reducere într-o ofertă de vânzare. Puteți reduce prețul pe o linie sau pe întreaga comandă.

Pașii comuni cu o vânzare obișnuită sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

Activați reducerile o singură dată, cu un cont de administrator:

- Deschideți **Vânzări → Configurare → Setări**.
- În secțiunea **Prețuri**, bifați **Reduceri** și apăsați **Salvează**.

După salvare, liniile ofertei au coloana **Reduc.%**, iar sub linii apare butonul **Reducere**.

## 1. Creați oferta

- În aplicația **Vânzări**, apăsați **Nou(ă)** și selectați clientul.
- Apăsați **Adăugați un produs**, selectați produsul și completați **Cantitate**.

În exemplu, 4 scaune la 500 lei dau o valoare fără taxe de 2.000 lei.

## 2. Acordați reducerea pe linie

- Completați procentul în coloana **Reduc.%** a liniei. În exemplu, introduceți 10.

Odoo recalculează suma, taxele și totalul. Valoarea fără taxe scade la 1.800 lei.

![Oferta cu 10 în coloana Reduc.% și totalurile recalculate, încadrate](images/vz005_01_reducere_linie.png)

## 3. Acordați reducerea pe întreaga comandă

- Apăsați butonul **Reducere**, de sub liniile comenzii.
- Selectați tipul reducerii și completați valoarea.
- Apăsați **Aplică**.

![Fereastra Reducere, cu Reducere globală selectată și butonul Aplică încadrate](images/vz005_02_asistent.png)

| Tip | Ce face Odoo |
|---|---|
| **Pe toate liniile de comandă** | Scrie procentul în coloana **Reduc.%** a fiecărei linii. |
| **Reducere globală** | Adaugă o linie separată cu preț negativ, calculată ca procent. |
| **Sumă fixă** | Adaugă o linie separată cu preț negativ, pentru suma introdusă. |

În exemplu, reducerea globală de 5% se aplică peste reducerea de pe linie. Odoo adaugă linia **Reducere** cu -90 lei.

![Oferta cu linia Reducere de -90 lei încadrată](images/vz005_03_globala.png)

Valoarea fără taxe devine 1.710 lei, iar totalul devine 2.069,10 lei. Dacă liniile au taxe diferite, Odoo face câte o linie de reducere pentru fiecare taxă.

:::{warning}
Linia de reducere nu se recalculează. Dacă modificați comanda, ștergeți linia de reducere și aplicați reducerea din nou.
:::

## 4. Confirmați comanda și facturați

- Verificați totalul și apăsați **Confirmă**.

:::{warning}
Cu o linie de reducere și facturare pe **Cantități livrate**, nu facturați înainte de livrare. Odoo creează atunci o notă de credit doar pentru reducere. Dacă ați creat-o, ștergeți ciorna.
:::

- Validați întâi livrarea.
- Apoi apăsați **Crează factura**, selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

Factura conține produsele și linia de reducere.

![Factura de client, cu produsul și linia Reducere](images/vz005_04_factura.png)

## 5. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din factură.

![Pagina Elemente jurnal a facturii cu reducere, cu liniile notei încadrate](images/vz005_05_nota.png)

În exemplu, reducerea globală micșorează venitul în același cont de venit:

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | 2.069,10 | |
| 707000 Venituri din vânzarea mărfurilor | | 1.800,00 |
| 707000 Venituri din vânzarea mărfurilor | | -90,00 |
| 442700 TVA colectată | | 359,10 |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Coloana **Reduc.%** sau butonul **Reducere** nu apare. | Cereți administratorului să activeze opțiunea **Reduceri**. |
| Ați aplicat de două ori **Reducere globală** sau **Sumă fixă**. | Odoo adaugă a doua linie. Ștergeți linia în plus. |
| Aveți o linie de reducere și selectați **Pe toate liniile de comandă**. | Ștergeți întâi linia de reducere, deoarece primește și ea procentul. |
| Vreți reduceri automate pe client sau pe cantitate. | Configurați listele de prețuri, după articolul [Configurare liste de preț](configurare-liste-de-pret.md). |

**Proces:** VZ005
