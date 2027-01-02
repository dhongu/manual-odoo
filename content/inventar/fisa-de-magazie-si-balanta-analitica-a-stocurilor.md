# Fișa de magazie și balanța analitică a stocurilor

**Fișa de magazie** arată, în ordine cronologică, intrările și ieșirile unui produs, cu stocul după fiecare operațiune. **Balanța analitică** arată, pentru fiecare produs, soldul inițial, intrările, ieșirile și soldul final, în cantitate și valoare.

Rapoartele din acest articol sunt funcții ale localizării românești. Apar numai dacă sunt instalate la dumneavoastră.

## Înainte de a începe

- Categoriile de produse au contul de stoc și contul de cheltuială potrivite, de exemplu **371** și **607** pentru mărfuri.
- Localizarea contabilă a stocului este instalată, deci livrările și minusurile de inventar generează automat nota 607 = 371.
- Recepțiile, livrările și facturile din perioadă sunt validate.
- Aveți acces la **Inventar** și drept de citire în **Contabilitate**.

Fără localizarea contabilă a stocului, livrarea nu generează notă automată. Poate apărea o diferență până la factura de vânzare sau până la închiderea de stoc.

## 1. Deschideți balanța analitică

- Deschideți aplicația **Inventar**.
- Deschideți **Raportare → Balanță analitică stocuri**.

Raportul se deschide pe luna curentă. Sus alegeți perioada, **Gestiuni / Locații** și **Produse**.

![Raportul Balanță analitică stocuri, cu filtrele de perioadă, gestiuni și produse](images/fmg_01_raport_filtre.png)

## 2. Vizualizați balanța analitică

- Desfășurați rândul **Stocuri**.
- Desfășurați un cont de stoc, de exemplu **371000 Mărfuri**.

Odoo afișează un rând pentru fiecare produs, cu stoc inițial, intrări, ieșiri și stoc final. Liniile fără produs apar la **Fără produs**.

![Contul 371 desfășurat pe produse, cu Sold sintetic și Diferență](images/fmg_02_balanta_produse.png)

În exemplu, imprimanta multifuncțională are 10 bucăți și 4.000 lei la început. Are intrări de 5 bucăți și 2.300 lei, ieșiri de 9 bucăți și 3.780 lei. Stocul final este 6 bucăți și 2.520 lei.

## 3. Vizualizați fișa de magazie

- Desfășurați un produs.

Prima linie este **Stoc inițial**. Urmează fiecare mișcare, cu data și documentul. Coloanele de stoc final arată stocul după acea mișcare.

![Fișa de magazie a imprimantei multifuncționale, cu stoc inițial și mișcările](images/fmg_03_fisa_produs.png)

## 4. Verificați Sold sintetic și Diferență

- **Sold sintetic** este soldul din notele contabile.
- **Diferență** este valoarea stocului minus soldul sintetic.

În mod normal, **Diferență** este zero. În exemplul de mai sus, imprimanta multifuncțională are stoc de 2.520 lei și sold sintetic de 2.520 lei.

O diferență apare când un document lipsește sau când cineva face o notă manuală. Exemplu: recepționați 4 tonere a câte 90 lei, iar factura nu a sosit. Stocul crește cu 360 lei, soldul sintetic nu se schimbă, deci **Diferență** este 360 lei.

## 5. Deschideți înregistrările contabile și explicația

- Pe linia contului sau a produsului, apăsați pictograma ⋮.
- Selectați **Înregistrări contabile**, ca să vedeți liniile din care se calculează soldul sintetic.

![Meniul liniei tonerului, cu Înregistrări contabile și Explică diferența](images/fmg_04_meniu_linie.png)

- Selectați **Explică diferența**.
- Verificați suma și deschideți documentele cu **Mișcări** sau **Comenzi**.

![Explică diferența pentru toner: 360 lei din recepția nefacturată](images/fmg_05_explica_diferenta.png)

Fereastra arată și ce este de făcut. Textul depinde de **Valorizare**:

- La **Perpetuă (la facturare)**, Odoo cere înregistrarea facturii.
- La **Periodică (la închidere)**, Odoo propune închiderea de stoc. Pentru o recepție nefacturată, nu o faceți.

Pentru recepția din exemplu:

- Dacă factura sosește în aceeași lună, înregistrați factura.
- Dacă nu sosește până la sfârșitul lunii, anunțați contabilul: marfa și datoria se înregistrează prin contul **408**.

Butonul **Rezumă cu AI** trimite cifrele unui serviciu de AI, deci folosiți-l doar dacă firma permite.

## 6. Generați nota de regularizare, numai după verificare

:::{warning}
Odoo postează nota imediat, pentru toate conturile de stoc. Verificați întâi cauza cu **Explică diferența** și stabiliți data cu contabilul.
:::

Cu localizarea contabilă instalată, notele se fac la fiecare mișcare. Închiderea nu este un pas lunar obligatoriu.

Nota de închidere aduce **Diferență** la zero, dar nu corectează cauza:

| Cauza diferenței | Ce face nota | Urmarea |
|---|---|---|
| Recepție fără factură | Debit **371**, credit **607**. | Nu apare datoria la furnizor, iar cheltuiala scade nejustificat. La sosirea facturii, marfa se înregistrează a doua oară pe **371**. |
| Notă manuală pe **371** | Compensează suma notei prin **607**. | O corecție voită își pierde efectul, iar o greșeală se mută în cheltuieli. |
| Marfă în tranzit între depozite | Înregistrează marfa pe **371**, deși este deja pe contul de transfer. | Marfa apare de două ori. Finalizați întâi recepțiile din tranzit. |

Dacă marfa vine cu aviz, bifați **Aviz** pe recepție, înainte de validare. Odoo face atunci nota 371 = 408, iar diferența nu apare.

Dacă contabilul confirmă regularizarea:

- Deschideți **Contabilitate → Examinare → Inventar → Evaluare stoc**.
- Verificați data și comparați **Stoc final** cu **Stoc final (val.)** din balanța analitică.
- Suma notei este **Diferență** din balanță, nu **Variație stoc** din această pagină.
- Dacă pagina arată sume la **Facturi de primit** sau **Facturi de emis**, cereți acordul contabilului.
- Apăsați **Generează înregistrare**.

![Pagina Evaluarea stocurilor, cu data, stocul final și butonul Generează înregistrare](images/fmg_06_evaluare_stocuri.png)

După notă, verificați din nou balanța.

## 7. Filtrați și deschideți fișa din produs

- Folosiți filtrele de perioadă, **Gestiuni / Locații** și **Produse**.
- În fișa produsului, apăsați **Fișă de magazie**. Butonul poate fi sub **Mai mult**.

![Butonul Fișă de magazie din fișa produsului](images/fmg_07_buton_produs.png)

Raportul se deschide filtrat pe produs.

## 8. Tipăriți fișa de magazie pe o gestiune

- Deschideți **Inventar → Raportare → Raport Fișă de magazie**.
- Completați **Locație** și verificați **Data**.
- Opțional, completați **Numai pentru produsele**.
- Apăsați **Afișare fișă** sau **Tipărire fișă**.

![Fereastra raportului, cu locația, perioada, produsele și butoanele](images/fmg_08_parametri_fisa.png)

**Afișare fișă** deschide un tabel pe conturi. Treceți pe **Listă** ca să vedeți mișcările. Rândul **INITIAL** este soldul de început, iar **FINAL** este soldul de sfârșit.

![Lista mișcărilor, cu rândurile INITIAL și FINAL](images/fmg_09_lista_miscari.png)

**Tipărire fișă** produce PDF-ul cu stocul după fiecare operație. Folosiți-l ca fișă de magazie (cod 14-3-8, OMFP 2634/2015). Fișa se ține separat pe fiecare loc de depozitare, deci alegeți o singură gestiune la **Locație**. În tabel, **Preț unitar** este media simplă a mișcărilor.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare linia **Fără cont de stoc**. | Completați contul de stoc pe categoria produselor. |
| Un transfer între depozite apare ca ieșire și intrare sau nu apare în raportul general. | Este o mutare între gestiuni, nu o vânzare. Filtrați pe **Gestiuni / Locații** ca să urmăriți o singură gestiune. |
| Factura sosește după o închidere care a acoperit recepția. | Anunțați contabilul: marfa este de două ori pe **371**. El alege corecția. |
| Luna se încheie, iar factura pentru marfa primită nu a sosit. | Contabilul înregistrează datoria prin **408** și corectează nota la sosirea facturii. Nu folosiți **Generează înregistrare** în locul acestei note. |
| **Diferență** este diferită de zero după închidere. | Deschideți **Explică diferența** și tratați cauzele rămase cu contabilul. |

**Proces:** ST007
