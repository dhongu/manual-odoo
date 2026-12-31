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

- Apăsați butonul cu perioada și selectați **Lună**, **Trimestru**, **An** sau **Date personalizate**.
- Pentru un singur cont, completați **Căutare** cu codul sau denumirea contului, de exemplu 401.
- Pentru un singur partener, apăsați **Parteneri** și selectați partenerul.

![Raportul pe decembrie 2026, cu exportul, căutarea, perioada și filtrul Parteneri încadrate](images/fct_02_raport.png)

După filtrare, raportul arată numai liniile partenerului, pe fiecare cont.

![Raportul filtrat pe un partener](images/fct_05_partener.png)

## 3. Desfășurați contul

- Apăsați săgeata din stânga contului.

Odoo afișează liniile contului:

- **Soldul inițial** apare dacă contul are sold dinaintea perioadei. La venituri și cheltuieli se calculează de la începutul anului;
- **Dată** și **Partener** arată când și cu cine a fost operațiunea;
- **Cont Corespondent** arată contul de pe partea opusă a notei;
- **Sold** se adună linie cu linie. Este debit minus credit, deci un sold cu minus este creditor.

Pe rândul contului, **Debit** și **Credit** includ și soldul inițial.

Dacă pe partea opusă sunt două sau mai multe conturi, apare **Diverși**.

![Cont desfășurat, cu Soldul inițial la 401100 și coloana Cont Corespondent](images/fct_03_desfasurat.png)

Exemplu din imagine: la o factură cu TVA apare **Diverși**, iar la plată apare contul băncii, 512101.

## 4. Deschideți nota unei linii

- Apăsați pictograma **⋮** de lângă linie.
- Apăsați **Afișare notă contabilă**.

![Meniul liniei, cu opțiunea Afișare notă contabilă](images/fct_04_nota.png)

Odoo deschide documentul din care provine linia.

## 5. Exportați fișa

- Pentru PDF, apăsați **PDF**.
- Pentru Excel, apăsați **XLSX**.

Butoanele sunt în stânga sus. Verificați pe ecran perioada, filtrul și soldurile înainte de export.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Contul nu apare. | Verificați perioada și starea documentelor. |
| O linie cu minus nu are cont corespondent. | Deschideți nota liniei. |
| Apare **Diverși** și vreți conturile exacte. | Deschideți nota liniei. |

**Proces:** CB025
