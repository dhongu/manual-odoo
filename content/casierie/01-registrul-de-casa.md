# Registrul de casă

În **Registrul de casă** înregistrați și urmăriți mișcările zilnice de numerar ale companiei: încasările de la clienți, plățile către furnizori și transferurile de numerar cu banca.

Companiile care au încasări sau plăți în numerar întocmesc zilnic registrul de casă. Fiecare registru acoperă o zi de lucru și cuprinde soldul inițial, lista mișcărilor și soldul final. Deoarece păstrează urma fiecărei încasări și plăți, vă ajută să găsiți diferențele de casă înainte de închiderea perioadei contabile.

## Cine lucrează în registru

| Rol | Ce poate face |
|---|---|
| Contabil, cu dreptul **Administrator** în aplicația **Contabilitate** | toate operațiunile, pe toate casele |
| Casier, cu dreptul **Operator registru de casă** | înregistrează operații, numără numerarul, înregistrează diferența, tipărește și închide ziua, doar pe casele la care este alocat |

Contabilul alocă fiecare casier în câmpul **Operatori casă** de pe jurnalul casei. Dacă lista este goală, niciun casier nu vede casa.

Casierul fără alte drepturi contabile nu vede butoanele **Încasare**, **Plată** și **Redeschide**. Încasările și plățile pe factură le înregistrează contabilul sau un utilizator cu dreptul **Facturare**. Casierul semnează chitanța pentru banii primiți.

![Registrul zilei văzut de casier, cu butoanele Operație, Numără numerarul și Închide ziua](images/zi_22_registru_casier.png)

## Înainte de a începe

- Verificați că aveți unul dintre rolurile din tabelul de mai sus.
- Verificați că există un jurnal de tip **Numerar** pentru casă.
- Dacă firma are mai multe case, de exemplu la sediu și la un punct de lucru, creați câte un jurnal de tip **Numerar** pentru fiecare.
- Selectați pe fiecare jurnal un cont de numerar propriu, deoarece soldurile a două jurnale cu același cont se amestecă.
- Dacă jurnalul are câmpul **Punct de lucru**, completați-l cu punctul de lucru al casei.

## 1. Deschideți lista registrelor de casă

- Contabil: în aplicația **Contabilitate**, deschideți meniul **Contabilitate → Registrul de casă**.
- Casier: deschideți aplicația **Registrul de casă**.

![Meniul Contabilitate, cu opțiunea Registrul de casă](images/zi_16_meniu_registru.png)

Puteți deschide lista și din tabloul de bord, cu un clic pe cardul casei.

Odoo afișează lista registrelor, cu un rând pentru fiecare casă și zi. Coloana **Stare** arată dacă ziua este **Deschisă** sau **Închisă**.

![Lista registrelor de casă, cu soldul inițial, soldul final și starea fiecărei zile](images/zi_02_lista_registre.png)

## 2. Deschideți registrul zilei

Registrul zilei se creează automat sau manual.

**Automat.** Când confirmați o încasare sau o plată în numerar, Odoo creează registrul pentru casa și data plății, dacă acesta nu există deja.

**Manual.** Dacă registrul zilei nu există, îl puteți crea din lista registrelor:

- Apăsați **Nou(ă)**.
- Verificați câmpul **Data**, pe care Odoo îl completează cu data curentă.
- În câmpul **Jurnal**, selectați jurnalul de tip **Numerar** al casei, apoi salvați registrul.

Odoo generează numărul registrului și calculează **Sold inițial**, care este egal cu soldul final al zilei precedente. Nu este nevoie să completați soldul manual.

Pentru aceeași casă și aceeași zi poate exista un singur registru, deci Odoo blochează salvarea celui de-al doilea.

![Registrul de casă al unei zile, cu butoanele de lucru, soldurile și lista de mișcări](images/zi_03_formular_registru.png)

## 3. Înregistrați o încasare

- Deschideți registrul zilei și apăsați **Încasare**.
- Selectați **Tip document**. Pentru o încasare de la un client, selectați **Chitanță client**.
- Selectați **Dispoziție de încasare** pentru sume restituite de un furnizor. Avansul de trezorerie restituit se înregistrează cu **Operație**, pe contul 542.
- Selectați clientul și completați câmpul **Valoare**.

![Încasarea în ciornă, completată](images/zi_17_incasare_ciorna.png)

- Apăsați **Confirmă**.

Odoo generează numărul documentului și trece încasarea direct în starea **Plătit**. Numărul începe cu **CH** la o chitanță de client și cu **DI** la o dispoziție de încasare.

![Încasarea confirmată, în starea Plătit](images/zi_18_incasare_confirmata.png)

Puteți încasa o factură și direct din factură, dacă selectați jurnalul casei în fereastra de plată.

## 4. Înregistrați o plată

- Deschideți registrul zilei și apăsați **Plată**.

Odoo deschide formularul cu **Tip document** = **Chitanță furnizor**, iar câmpul partenerului se numește **Furnizor**.

- Selectați furnizorul și completați câmpul **Valoare**.

![Plata în ciornă, completată](images/zi_19_plata_ciorna.png)

- Apăsați **Confirmă**.

Odoo generează numărul documentului și trece plata direct în starea **Plătit**. Numărul începe cu **PL** la o chitanță de furnizor și cu **DP** la o dispoziție de plată.

![Plata confirmată, în starea Plătit](images/zi_20_plata_confirmata.png)

## 5. Înregistrați un transfer de numerar cu banca

Folosiți butonul **Operație** pentru mișcările fără factură: transferul cu banca, un avans de trezorerie sau restituirea unui avans.

:::{important}
Odoo nu verifică plafoanele de numerar la mișcările făcute cu **Operație**.
:::

:::{important}
Nu folosiți **Operație** pentru o factură, deoarece factura rămâne neîncasată în Odoo.
:::

:::{warning}
Sensul operației se referă la casă, nu la bancă. Dacă selectați sensul greșit, soldul casei este greșit.
:::

- **Depunere**: banii intră în casă, ridicați de la bancă, de exemplu pentru mărunt sau pentru plăți curente.
- **Retragere**: banii ies din casă și se depun la bancă.

Pentru a înregistra transferul:

- Deschideți registrul zilei și apăsați **Operație**.
- În câmpul **Operație**, selectați **Depunere** sau **Retragere**.
- Completați câmpurile **Suma** și **Descriere**.
- Verificați câmpul **Cont**. Pentru un transfer cu banca, păstrați contul de transfer intern propus de Odoo, de regulă 581.
- Pentru un avans de trezorerie sau restituirea lui, înlocuiți contul cu 542. Completați **Partener** cu titularul avansului.
- Apăsați **Confirmare**.

:::{important}
**Operație** nu emite dispoziția de plată sau de încasare. Întocmiți-o separat și treceți numărul ei în **Descriere**.
:::

![Fereastra Operațiune registrul de casă, cu câmpurile Operație, Suma, Descriere, Partener și Cont](images/zi_04_wizard_operatiune.png)

Odoo generează nota contabilă și adaugă mișcarea în registru. Nota conține doar partea de casă a transferului, deci partea de bancă se înregistrează separat, din extrasul de cont.

### Transferul între două case

- Faceți **Retragere** pe prima casă și **Depunere** pe a doua, ambele cu contul de transfer intern propus de Odoo.

Dintre conturile de casă și de bancă, casierul poate folosi doar acest cont. Dacă nu sunteți alocat pe ambele case, cealaltă parte o înregistrează casierul ei sau contabilul.

### Câmpul Partener

Câmpul **Partener** este opțional. La un transfer cu banca, el arată doar cine este asociat cu mișcarea de numerar: angajatul care a adus banii, administratorul care a depus sau a ridicat suma ori banca, dacă are o fișă de contact.

Dacă nu este implicată o anumită persoană, lăsați câmpul necompletat. Suma și conturile din nota contabilă rămân aceleași.

## 6. Verificați soldul curent

- Deschideți registrul zilei și verificați câmpul **Sold final**, care este egal cu **Sold inițial** plus totalul mișcărilor.

Odoo recalculează soldul după fiecare mișcare, pentru ziua respectivă și pentru zilele următoare. Dacă pagina nu afișează soldul actualizat, apăsați **Împrospătare**.

Dacă o încasare sau o plată confirmată lipsește din registru, cereți contabilului să verifice conturile metodelor de plată ale jurnalului.

## 7. Tipăriți sau exportați registrul

Formatul depinde de perioada de care aveți nevoie:

| Perioada | Format | De unde |
|---|---|---|
| O zi | PDF | registrul deschis |
| Mai multe zile, câte un registru pe zi | PDF | lista registrelor |
| Un interval de date | PDF sau XLSX (Excel) | raportul **Registru de casă** |

### Registrul unei zile

- Deschideți registrul zilei și apăsați **Tipărire**.

Pentru mai multe zile, selectați rândurile în lista registrelor și apăsați **Tipărire**.

Puteți tipări și din meniul **Acțiuni**: apăsați rotița de lângă numărul registrului, apoi selectați **Tipăriți → Registrul de casă**.

![Meniul Acțiuni al registrului, cu opțiunea de tipărire](images/zi_21_actiuni_tiparire.png)

Odoo generează un fișier PDF cu soldul reportat din ziua precedentă, toate mișcările zilei, totalul încasărilor, totalul plăților și soldul de la sfârșitul zilei.

![Registrul de casă tipărit, cu soldul reportat, mișcările zilei, totalurile și soldul de la sfârșitul zilei](images/zi_05_raport_pdf.png)

### Registrul pe un interval de date

- Deschideți meniul **Raportare → Rapoarte de extras → Registru de casă** și selectați intervalul de date.
- Dacă aveți mai multe case, selectați jurnalul casei în filtrul **Jurnale**.

![Raportul Registru de casă pe luna curentă, cu câte o secțiune pentru fiecare zi](images/reg_01_registru_deschis.png)

- Apăsați pe rândul unei zile pentru a afișa mișcările zilei.

Odoo afișează rândul **Report (sold ziua precedentă)**, mișcările zilei și rândul **Sold final (report ziua următoare)**. Fiecare mișcare are suma în **Încasări** sau **Plăți**, **Cont corespondent** și **Sold**.

![O zi desfășurată în raport: rândul de report, mișcările cu sold după fiecare operațiune și rândul de sold final](images/reg_03_zi_report_linii_sold.png)

- Pentru a deschide nota contabilă a unei mișcări, apăsați pictograma ⋮ de pe rând și selectați **Afișare notă contabilă**.
- Verificați că în coloana **Sold** nu există valori negative, apoi apăsați **PDF** sau **XLSX**.

Odoo generează fișierul pentru intervalul selectat.

:::{important}
Soldul casei nu poate fi negativ. Un sold negativ arată că lipsește o operațiune sau că o operațiune are data greșită.
:::

## Pasul următor

La sfârșitul zilei, numărați numerarul și închideți ziua:

- Deschideți registrul zilei și apăsați **Numără numerarul**, apoi introduceți numărul de bancnote și de monede.
- Dacă apare o diferență, stabiliți cu contabilul contul potrivit și apăsați **Înregistrează diferența**.
- Apăsați **Închide ziua** și confirmați cu **Ok**.

:::{warning}
După închidere, Odoo blochează orice notă contabilă pe contul casei cu data zilei închise sau cu o dată anterioară.
:::

**Proces:** CB007
