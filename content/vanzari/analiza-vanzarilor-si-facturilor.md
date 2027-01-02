# Analiza vânzărilor și a facturilor

Acest articol arată cum răspundeți din rapoarte la întrebări despre vânzări și achiziții. Se adresează managerului de vânzări, agentului de vânzări și achizitorului.

Odoo are două analize diferite:

- **Analiza vânzări** pornește de la comenzile de vânzare și de la oferte;
- **Analiza Facturilor** pornește de la facturi și de la notele de credit.

| Raport | Unde îl deschideți | Ce se adaugă față de Odoo standard |
|---|---|---|
| Pagina **Istoric** | Fișa produsului | Pagina întreagă: cantități facturate pe ani |
| **Analiza Facturilor** pe un produs | Butonul **Facturat** de pe fișa produsului | Butonul, care deschide analiza deja filtrată |
| **Analiza Facturilor** | **Facturare → Raportare → Management → Analize facturi** | Grupările **Județ** și **Produs** și câmpul **Furnizor implicit** |
| **Analiza vânzări** | **Vânzări → Raportare → Vânzări** | Câmpul **E-mail partener** |

Indicatorii (cantități și valori) sunt cei standard din Odoo. Dacă aveți aplicația de contabilitate completă, meniul **Facturare** se numește **Contabilitate**.

:::{important}
**Marjă** și **Valoare stocuri** folosesc costul actual al produsului, nu costul de la data facturii. Nu le folosiți ca rezultat contabil.
:::

Analiza nu se compară direct cu balanța. Ea nu cuprinde veniturile înregistrate fără factură și notele manuale, dar cuprinde facturile de avans.

Analiza și pagina **Istoric** nu înlocuiesc jurnalele de TVA și nu sunt bază pentru declarații.

## Înainte de a începe

Faceți aceste setări o singură dată:

- Completați județul pe fișa firmei client, nu doar pe adresele ei de livrare.
- Completați furnizorii pe fiecare produs, în pagina **Achiziții**.
- Completați câmpul **E-mail** pe fișele clienților.
- Acordați rolul **Administrator** în **Vânzări** doar utilizatorilor care pot vedea e-mailurile clienților.
- Pentru meniul **Analize facturi**, utilizatorul are nevoie de acces la facturare.
- Pentru butonul **Facturat**, utilizatorul are nevoie de drepturi de vânzări sau de facturare.

Odoo reface istoricul produselor o dată pe zi. Dacă doriți istoricul imediat după instalare, administratorul îl construiește manual:

- Activați modul dezvoltator.
- Deschideți **Setări → Tehnic → Automatizare → Acțiuni planificate**.
- Deschideți **Actualizare istoric facturat pe produs, pe ani** și apăsați **Rulează manual**.

![Acțiunea planificată Actualizare istoric facturat pe produs, pe ani: se execută la 1 zi, este activă și are butonul Rulează manual](images/avf_05_actiune_programata.png)

## 1. Cât am cumpărat și cât am vândut dintr-un produs, pe ani?

- Deschideți fișa produsului din **Vânzări**, **Achiziții** sau **Inventar**.
- Deschideți pagina **Istoric**.

Tabelul are câte un rând pe an, cu anul cel mai recent sus:

- **Cantitate intrare**: cantitatea de pe facturile furnizorilor, minus notele de credit ale furnizorilor;
- **Cantitate ieșire**: cantitatea de pe facturile către clienți, minus notele de credit către clienți.

Cantitățile sunt în unitatea de măsură a produsului și includ toate variantele. Facturile în ciornă sau anulate nu intră. Rândurile nu se pot modifica.

Dacă tocmai ați validat facturi, apăsați **Reîmprospătare** sub tabel.

![Fișa unui produs, pagina Istoric: anii 2026, 2025 și 2024 cu Cantitate intrare și Cantitate ieșire, butonul Facturat sus și butonul Reîmprospătare sub tabel](images/avf_01_produs_istoric.png)

Acestea sunt cantități facturate, nu cantități de stoc. Ele pot diferi de recepții și de livrări. Pentru stoc, folosiți rapoartele din **Inventar**.

:::{important}
O notă de credit doar pentru preț, cu cantitate pe linia produsului, scade și cantitatea din istoric.
:::

## 2. Ce cantitate și ce valoare am facturat dintr-un produs, pe ani?

- Pe fișa produsului, apăsați butonul **Facturat**.
- Selectați vizualizarea pivot, din dreapta sus.

Odoo deschide **Analiza Facturilor** cu filtrul **Facturat**, adică doar documentele validate. Raportul cuprinde facturile și notele de credit către clienți, grupate pe ani.

Un agent care vede în Vânzări doar documentele proprii vede aici doar o parte din facturi. Totalurile lui nu sunt totalurile firmei.

- Citiți **Cantitatea produsului** și **Valoare fără taxe** pe rândul anului.
- Folosiți ultimele două coloane pentru totalul net, după notele de credit.

![Analiza Facturilor deschisă din produs: anii pe rânduri, coloanele Factură client și Notă credit client, cu cantitatea și valoarea fără taxe](images/avf_02_analiza_produs.png)

Pentru o variantă, butonul **Facturat** de pe fișa variantei arată doar facturile ei. Pentru achiziții, folosiți pagina **Istoric** sau filtrul **Furnizori** din analiza facturilor.

## 3. Cât vindem în fiecare județ?

- Deschideți **Facturare → Raportare → Management → Analize facturi**.
- Selectați vizualizarea pivot.

Raportul se deschide cu filtrele **Facturat** și **Clienți** și este grupat pe luni.

- În bara de căutare, ștergeți doar gruparea pe luni.
- La **Grupează după**, selectați **Județ**.

:::{note}
Dacă ștergeți filtrul **Clienți**, apar și facturile furnizorilor, cu minus.
:::

![Analiza Facturilor cu filtrele Facturat și Clienți, grupată după Județ: trei județe pe rânduri și categoriile de produse pe coloane](images/avf_03_analiza_judet.png)

Județul este cel de pe fișa firmei client, așa cum este completată astăzi. Dacă modificați adresa, se schimbă și repartiția facturilor vechi.

Cu gruparea **Produs** vedeți vânzările pe produse, în același raport.

## 4. Cât vindem din marfa fiecărui furnizor?

- În același raport, păstrați filtrele **Facturat** și **Clienți**.
- Ștergeți gruparea **Județ**.
- La **Grupează după**, deschideți **Grup personalizat** și selectați **Furnizor implicit**.

![Analiza Facturilor grupată după Furnizor implicit: doi furnizori pe rânduri, cu valoarea fără taxe](images/avf_04_analiza_furnizor.png)

**Furnizor implicit** este un furnizor trecut pe produs, nu furnizorul de la care ați cumpărat efectiv marfa. Dacă produsul are mai mulți furnizori, Odoo îl ia pe cel al cărui contact a fost creat primul.

## 5. Ce e-mailuri au clienții cu comenzi și cât au comandat?

Acest pas cere rolul **Administrator** în **Vânzări**.

- Deschideți **Vânzări → Raportare → Vânzări** și selectați vizualizarea pivot.
- Deschideți meniul barei de căutare, din săgeata din dreapta ei.
- La **Grupează după**, deschideți **Grup personalizat** și selectați **E-mail partener**.

Raportul pornește cu filtrele **Comenzi de vânzare** și **Data comenzii: Ultimele 365 de zile**. Fiecare rând este o adresă de e-mail, cu totalurile comenzilor ei.

![Analiza vânzări în vizualizarea pivot, grupată după E-mail partener: câte un rând pentru fiecare adresă, cu cantitatea comandată](images/avf_02_grupare_email.png)

Pentru o anumită adresă, selectați **Filtru personalizat...** și câmpul **E-mail partener**.

Raportul arată e-mailul de astăzi de pe fișa clientului comenzii, și pentru comenzile vechi. E-mailul este o dată personală, deci folosiți-l doar conform regulilor companiei. Înainte de a-l folosi în marketing, confirmați temeiul cu responsabilul cu protecția datelor.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Pagina **Istoric** este goală | Verificați că produsul are facturi validate. Apoi apăsați **Reîmprospătare**. |
| O factură validată azi lipsește din **Istoric** | Apăsați **Reîmprospătare** pe produs. |
| Anul din **Istoric** diferă de anul din analiză | **Istoric** folosește data contabilă, iar analiza folosește data facturii. |
| Butonul **Facturat** dă o eroare de acces | Cereți drepturi de vânzări sau de facturare. |
| Aveți mai multe companii | **Istoric** adună toate companiile. Analiza arată doar companiile selectate. |
| Vânzările apar pe județul **Fără** | Completați județul pe fișa firmei client. |
| Produse pe furnizorul **Fără** | Completați furnizorul pe produs, în pagina **Achiziții**. |
| Un rând fără e-mail în analiza vânzărilor | Completați **E-mail** pe fișa clientului. |
| Nu găsiți **E-mail partener** sau meniul **Raportare** din **Vânzări** | Verificați rolul: ambele cer **Administrator** în **Vânzări**. |
| Vreți comenzile pe județe, nu facturile | În **Analiza vânzări**, grupați după **Statul clientului**, din **Grup personalizat**. |
