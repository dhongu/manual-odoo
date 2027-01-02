# Configurare plan recurent

Un plan recurent stabilește cât de des facturați un abonament. El stabilește și ce poate face clientul singur în portal.

## Înainte de a începe

- Aplicația **Abonamente** este instalată.
- Produsele de abonament există, dacă vreți să puneți prețuri pe plan (vedeți [Configurare produse](configurare-produse.md)).

Odoo vine cu planurile **Lunar** și **Anual**. Creați un plan nou numai dacă aveți alte reguli.

## 1. Creați planul

- Deschideți **Abonamente → Configurare → Planuri recurente**.
- Apăsați **Nou(ă)**.

![Meniul Planuri recurente și butonul Nou(ă)](images/pla_01_meniu.png)

## 2. Completați detaliile

- Scrieți numele planului în **Nume**.
- La **Perioadă de facturare**, completați un număr și alegeți **Săptămâni**, **Luni** sau **Ani**. Pentru servicii continue, nu depășiți un an.
- Bifați **Aliniază la începutul perioadei** dacă vreți facturare în prima zi a fiecărei perioade.
- La **Închidere automată**, completați după câte zile de întârziere se închide abonamentul.
- La **Șablon E-mail factură client**, alegeți mesajul cu care pleacă factura. Fără șablon, Odoo nu trimite automat factura.

Dacă perioada trece în altă lună, venitul se împarte pe luni. Vedeți [Comandă de vânzare abonament](comanda-de-vanzare-abonament.md).

![Numele, perioada și regulile de închidere ale planului](images/pla_02_nume_facturare.png)

## 3. Stabiliți ce poate face clientul

În secțiunea **Autoservire**, bifați numai ce permiteți:

| Opțiune | Clientul poate |
|---|---|
| **De închis** | să închidă abonamentul; alegeți **La dată** sau **Sfârșitul perioadei** |
| **Pauzabil** | să pună abonamentul în pauză (nu și la abonamentele plătite la sfârșit de perioadă) |
| **Adăugare produse** | să ceară o ofertă suplimentară pentru cantități; se modifică numai produsele opționale |
| **Reînnoire** | să creeze o ofertă de reînnoire |
| **Planuri opționale** | să treacă la alt plan, printr-o ofertă nouă |

![Opțiunile de autoservire ale planului](images/pla_03_autoservire.png)

## 4. Adăugați prețuri (opțional)

- În pagina **Prețuri**, apăsați **Adăugă o linie**.
- Alegeți produsul și completați **Preț**.
- Salvați.

Prețul de pe plan înlocuiește prețul obișnuit al produsului pentru acest plan. Pentru un preț pe o listă de prețuri, folosiți pagina **Prețuri** a produsului.

:::{important}
Nu lăsați rânduri fără produs. Un astfel de rând se salvează cu preț zero.
:::

![Prețul unui produs pe planul recurent](images/pla_04_preturi.png)

## 5. Urmăriți abonamentele planului

În partea de sus a planului apar două butoane:

- **Abonamente**: comenzile cu abonament pe acest plan.
- **Articole abonament**: liniile recurente ale acelor comenzi.

![Butoanele Abonamente și Articole abonament](images/pla_05_butoane.png)

**Proces:** AB001
