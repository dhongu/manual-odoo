# Comandă de vânzare cu reducere

Acest articol descrie cum acordați o reducere într-o ofertă de vânzare. Puteți reduce prețul pe o linie sau pe întreaga comandă.

Pașii comuni cu o vânzare obișnuită sunt detaliați în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

Activați reducerile o singură dată, cu un cont de administrator:

- Deschideți **Vânzări → Configurare → Setări**.
- În secțiunea **Prețuri**, selectați **Reduceri**.
- Apăsați **Salvează**.

![Setările aplicației Vânzări, cu opțiunea Reduceri bifată în secțiunea Prețuri](images/vz005_00_activare_reduceri.png)

După salvare, liniile ofertei au coloana **Disc.%**, iar sub linii apare butonul **Reducere**.

## 1. Deschideți aplicația Vânzări

- Deschideți aplicația **Vânzări**. Odoo afișează lista de oferte.

![Lista de oferte din aplicația Vânzări, cu butonul Nou(ă)](images/vz005_01_accesare_modul_vanzari.png)

## 2. Creați oferta

- Apăsați **Nou(ă)** și selectați clientul în câmpul **Client**.
- Apăsați **Adaugă linie** și selectați produsul în coloana **Descriere**.
- Completați coloana **Cantitate**.

În exemplu, 10 bucăți la 200 lei dau o valoare fără taxe de 2.000 lei.

![Oferta cu o linie de 10 lămpi, coloana Disc.% și butonul Reducere](images/vz005_02_creare_oferta_noua_de_vanzare.png)

## 3. Acordați reducerea pe linia de produs

- Completați procentul în coloana **Disc.%** a liniei. În exemplu, introduceți 5.

Odoo recalculează coloana **Sumă**, taxele și totalul. Valoarea fără taxe scade la 1.900 lei.

Sub totaluri, **Avantaj total** arată cât economisește clientul, cu taxe incluse.

![Linia cu reducere de 5%, cu suma de 1.900 lei](images/vz005_03_acordare_reducere_pe_linia_de_produs.png)

O valoare negativă mărește prețul. În acest caz, documentul clientului nu are coloană de reducere și arată prețul unitar mărit.

O reducere pozitivă apare clientului într-o coloană separată.

## 4. Acordați reducerea pe întreaga comandă

- Apăsați butonul **Reducere**, aflat sub liniile comenzii.
- Selectați tipul reducerii.
- Completați câmpul **Reducere** și apăsați **Aplică**.

| Tip | Ce face Odoo |
|---|---|
| **Pe toate liniile de comandă** | Scrie procentul în coloana **Disc.%** a fiecărei linii. |
| **Discount Global** | Adaugă o linie separată cu preț negativ, calculată ca procent. |
| **Sumă fixă** | Adaugă o linie separată cu preț negativ. Suma introdusă include taxele. |

La **Sumă fixă**, dacă introduceți 100, totalul comenzii scade cu 100 lei.

![Fereastra Reducere, cu opțiunea Discount Global și procentul 10](images/vz005_04_acordare_reducere_pe_intreaga_comanda_de_vanzare.png)

În exemplu, reducerea globală de 10% se aplică peste reducerea de pe linie. Odoo adaugă linia **Reducere** cu -190 lei.

Valoarea fără taxe devine 1.710 lei, iar totalul devine 2.069,10 lei.

Dacă liniile au taxe diferite, Odoo adaugă câte o linie de reducere pentru fiecare taxă.

![Comanda cu linia de produs și linia separată de reducere](images/vz005_04_rezultat_reducere_globala.png)

:::{warning}
Linia de reducere nu se recalculează. Dacă modificați comanda, ștergeți linia de reducere și aplicați reducerea din nou.
:::

## 5. Confirmați comanda

- Verificați totalul comenzii.
- Apăsați **Confirmă**.

Oferta trece în starea **Comandă de vânzare**, iar Odoo creează livrarea.

:::{important}
Cu o linie de reducere, butonul **Crează factura** poate apărea înainte de livrare. Nu îl folosiți înainte de livrare: Odoo creează o factură de storno doar pentru reducere, fără o vânzare facturată. Dacă ați creat-o, ștergeți ciorna.
:::

![Comanda de vânzare confirmată, cu butonul Livrare și linia de reducere](images/vz005_05_confirmare_comanda_de_vanzare.png)

Validați întâi livrarea. Apoi creați factura: ea conține produsele și linia de reducere.

Livrarea și factura sunt descrise în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Coloana **Disc.%** sau butonul **Reducere** nu apare. | Cereți administratorului să activeze opțiunea **Reduceri**. |
| Ați aplicat de două ori **Discount Global** sau **Sumă fixă**. | Odoo adaugă a doua linie. Ștergeți linia în plus. |
| Aveți o linie de reducere și alegeți **Pe toate liniile de comandă**. | Ștergeți întâi linia de reducere, deoarece primește și ea procentul. |
| Folosiți **Pe toate liniile de comandă** după reduceri completate manual. | Odoo le înlocuiește. Modificați apoi liniile care au altă reducere. |
| Apare mesajul „Sumă de discount invalidă”. | Introduceți un procent de cel mult 100. |
| Comanda este blocată sau anulată. | Butonul apare inactiv, cu eticheta **Reduceri**. Nu mai puteți aplica reduceri din el. |
| Vreți reduceri automate pe client sau pe cantitate. | Configurați listele de prețuri, după articolul [Configurare liste de preț](configurare-liste-de-pret.md). |
| Vreți promoții sau cupoane. | În **Vânzări → Configurare → Setări**, bifați **Promoții, Fidelizare & Card cadou**. Pe ofertă apar butoanele **Cod cupon** și **Recompensă**. Programele se configurează în meniul **Promoții**. |

**Proces:** VZ005
