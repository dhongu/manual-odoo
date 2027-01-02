# E-factura clienți

Trimiteți factura de client în Spațiul Privat Virtual (SPV) al ANAF și urmăriți răspunsul. Odoo generează singur fișierul XML al e-Facturii.

Trimiteți factura în cel mult 5 zile lucrătoare de la emitere.

## Înainte de a începe

- Administratorul a configurat tokenul ANAF în setările de contabilitate, la **E-Factura românească**.
- Firma dumneavoastră are completat județul în adresă.
- Clientul are țara, județul, localitatea și strada. Un client firmă are și codul fiscal.
- Factura este confirmată (starea **Postat**).

Dacă firma folosește controalele suplimentare de e-Factura, Odoo nu confirmă factura când lipsește o parte din adresă. Odoo nu trimite nici factura unei firme fără cod fiscal.

## 1. Trimiteți factura

- Deschideți **Facturare → Clienți → Facturi** și factura.
- Apăsați **Trimite**.
- Verificați că este selectată opțiunea **Trimite E-Factura către SPV**.
- Selectați **prin e-mail** numai dacă trimiteți factura și clientului. Clientul are nevoie de o adresă de e-mail.
- Apăsați **Trimite**.

![Fereastra Trimite, cu opțiunile Trimite E-Factura către SPV și prin e-mail și cu fișierul XML atașat](images/efc_01_trimitere.png)

Factura primește starea **Trimis** și un **Index E- Factură**. Pentru un client din altă țară, opțiunea de trimitere în SPV nu este selectată. Întrebați contabilul dacă factura se trimite, deoarece unele vânzări cu locul livrării în România se trimit.

## 2. Preluați răspunsul ANAF

- Pe factură, deschideți pagina **E- Factură**.
- Apăsați **Preia starea**.

![Pagina E- Factură a unei facturi trimise, cu butoanele Preia starea și Descarcă documentul trimis](images/efc_02_preia_starea.png)

| Stare | Ce înseamnă |
|---|---|
| **Trimis** | ANAF prelucrează factura. Preluați starea mai târziu. |
| **Validat** | ANAF a acceptat factura în sistem. |
| **Respins** | ANAF a găsit o eroare. Motivul apare în istoricul facturii. |
| **Neindexat** | ANAF nu a răspuns la timp cu un index. |

Odoo preia stările și automat, o dată pe zi. Dacă firma folosește controalele suplimentare, Odoo verifică facturile mai des.

:::{important}
O factură **Trimis** sau **Validat** nu mai poate fi readusă în ciornă. Pentru o factură **Trimis**, preluați întâi starea.
:::

O factură **Validat** nu se mai modifică. Pentru o corecție, cereți contabilului să emită o notă de credit și, dacă este cazul, o factură nouă. Trimiteți-le și pe acestea în SPV.

## 3. Trimiteți mai multe facturi

- În lista **Facturi**, selectați facturile.
- Apăsați **Trimite**. Fereastra arată câte facturi merg în SPV și câte pe e-mail.
- Apăsați **Trimite**.

![Fereastra de trimitere în lot, cu numărul facturilor pentru SPV și pentru e-mail](images/efc_05_trimitere_in_lot.png)

Odoo trimite facturile în fundal. E-mailul pleacă la clienții care au e-mailul ca metodă de trimitere.

Dacă firma folosește trimiterea din listă, puteți trimite numai în SPV, fără e-mail:

- Selectați facturile și deschideți **Acțiuni**.
- Apăsați **Trimite în SPV**. Odoo sare peste facturile clienților din alte țări.

![Meniul Acțiuni cu opțiunea Trimite în SPV pentru două facturi selectate](images/efc_04_trimite_in_spv.png)

## 4. Urmăriți stările în listă

- Din butonul de coloane al listei, afișați coloana **Stare E-Factura**.
- Ca să grupați facturile, selectați gruparea **Stare E-Factura**.
- Ca să vedeți numai respingerile, selectați filtrul **E-Factura refuzată**.

![Lista facturilor cu coloana Stare E-Factura: Respins, Trimis, Validat](images/efc_03_lista_stare.png)

O factură fără stare nu a fost trimisă în SPV. Pentru mai multe facturi trimise, folosiți **Acțiuni → Preia starea E-Factura**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul **Tokenul de acces românesc nu a fost găsit**. | Cereți administratorului să genereze tokenul. |
| Apare mesajul **Câmpul 'Județ' este obligatoriu**. | Completați județul pe firma numită în mesaj. |
| Apare mesajul **Partenerul(ii) trebuie să aibă o adresă de email**. | Completați e-mailul clientului sau deselectați **prin e-mail**. |
| Factura are starea **Respins** sau **Neindexat**. | Vedeți [E-factura clienți: corectare și trimitere automată](e-factura-clienti-corectare-si-trimitere-automata.md). |
| Vreți să vedeți răspunsurile din SPV ca listă de mesaje. | Vedeți [Mesaje SPV](mesaje-spv.md). |

**Proces:** CB001
