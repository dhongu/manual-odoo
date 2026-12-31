# Fișa de Cont

**Fișa de Cont** arată, pe conturi și în ordine cronologică, soldul inițial, rulajele, contul corespondent și soldul după fiecare linie. O folosiți la verificarea unui cont și la închiderea de lună.

Ecranul apare numai dacă funcția este instalată la firma dumneavoastră.

## Înainte de a începe

- Firma are România ca țară.
- Aveți un drept de acces la contabilitate.
- Documentele sunt confirmate.

## 1. Deschideți raportul

- Deschideți **Contabilitate → Raportare → Fișă de Cont**, din grupul **Registre**. Dacă folosiți numai facturarea, aplicația se numește **Facturare**.

![Meniul Raportare, cu intrarea Fișă de Cont încadrată](images/fct_01_meniu.png)

Raportul se deschide pe luna curentă. Fiecare cont cu mișcări stă pe un rând.

## 2. Alegeți perioada și contul

- Apăsați butonul cu perioada și selectați **Lună**, **Trimestru**, **An fiscal** sau **Date personalizate**.
- Pentru un singur cont, completați **Căutare** cu codul sau denumirea contului, de exemplu 401.

![Raportul pe decembrie 2026, cu butonul de perioadă și căutarea încadrate](images/fct_02_raport.png)

## 3. Desfășurați contul

- Apăsați săgeata din stânga contului.

Odoo afișează liniile contului:

- **Soldul inițial** apare dacă contul are sold dinaintea perioadei. La venituri și cheltuieli se calculează de la începutul anului;
- **Dată** și **Partener** arată când și cu cine a fost operațiunea;
- **Cont Corespondent** arată contul de pe partea opusă a notei;
- **Sold** se adună linie cu linie. Este debit minus credit, deci un sold cu minus este creditor.

Pe rândul contului, **Debit** și **Credit** includ și soldul inițial.

Dacă pe partea opusă sunt două sau mai multe conturi, apare **Diverși**.

![Conturi desfășurate, cu Soldul inițial la 512100 și coloana Cont Corespondent](images/fct_03_desfasurat.png)

Exemplu din imagine: contul 401100 are două facturi de achiziție și o plată. La facturi apare **Diverși**, iar la plată apare contul băncii.

## 4. Deschideți nota unei linii

- Apăsați pictograma **⋮** de lângă linie.
- Apăsați **Afișare notă contabilă**.

![Meniul liniei, cu opțiunea Afișare notă contabilă](images/fct_04_nota.png)

Odoo deschide documentul din care provine linia.

## 5. Exportați fișa

- Pentru PDF, apăsați **Tipăriți**.
- Pentru Excel, apăsați pictograma roții și selectați **XLSX**.

![Butonul Tipăriți, pictograma roții și opțiunea XLSX încadrate](images/fct_05_export.png)

Verificați pe ecran perioada și soldurile înainte de export.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Parteneri** afișează **Ups!** | Apăsați **Închide**. Raportul rămâne deschis. Anunțați administratorul, deoarece filtrul are nevoie de o corecție. |
| Contul nu apare. | Verificați perioada și starea documentelor. |
| O linie cu minus nu are cont corespondent. | Deschideți nota liniei. |
| Apare **Diverși** și vreți conturile exacte. | Deschideți nota liniei. |

**Proces:** CB025
