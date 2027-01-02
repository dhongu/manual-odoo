# Preluarea soldurilor inițiale

Când firma începe lucrul în Odoo, soldurile din balanța vechiului program se aduc printr-o sincronizare a planului de conturi. Odoo compară soldurile lui cu cele introduse de dumneavoastră și înregistrează numai diferențele.

## Înainte de a începe

- Conturile din balanță există și în Odoo (vedeți [Administrarea planului de conturi](plan-de-conturi.md)).
- Aveți balanța de verificare finală din vechiul program, la data trecerii, de exemplu 31.12.2025.
- Aveți soldurile clienților și furnizorilor pe parteneri, iar partenerii există în Odoo cu același nume.
- Data trecerii nu se află într-o perioadă blocată.

## 1. Creați sincronizarea

Dacă aduceți clienții și furnizorii pe parteneri, faceți întâi sincronizările de la pasul 5. Sincronizarea generală se face ultima, deoarece ea închide și contul tehnic folosit acolo.

- Deschideți **Contabilitate → Configurare → Contabilitate → Sincronizare plan de conturi** și apăsați **Nou(ă)**.
- Completați un nume ① și data ② la care este întocmită balanța. Nota contabilă va avea aceeași dată.
- Lăsați câmpul **Cont** necompletat, pentru a aduce toate conturile.
- La **Mod de postare**, păstrați **Doar solduri de deschidere**.
- Verificați cu contabilul **Cont de echilibrare** și **Jurnal**. Un jurnal separat vă ajută să recunoașteți mai târziu notele cu solduri inițiale.

![Sincronizarea nouă cu numele, data și butoanele Generează liniile și Afișează](images/sold_01_antet.png)

## 2. Generați și completați liniile

- Apăsați **Generează liniile** ③, pentru ca Odoo să creeze câte o linie pentru fiecare cont.
- Apăsați **Afișează** ④ ca să deschideți lista liniilor.
- Pentru a o lua de la capăt cu sumele, folosiți **Șterge sumele externe**. Butonul **Șterge liniile** le elimină cu totul.
- Apăsați pe o clasă din stânga, de exemplu **4**, pentru a ajunge mai repede la conturile ei.
- Completați soldul debitor în **Debit Extern** ① și soldul creditor în **Credit Extern** ②. Un cont are sold pe o singură parte.

![Liniile sincronizării cu soldurile externe ale conturilor din clasa 4](images/sold_02_linii.png)

Dacă Odoo are deja înregistrări la acea dată, coloanele externe pornesc de la valorile lor. Un cont fără sold în balanța veche primește **0** în ambele coloane.

## 3. Verificați și postați diferențele

Înainte de postare, totalul debitelor trebuie să fie egal cu totalul creditelor, la fel ca în balanța veche.

- Reveniți la sincronizare și verificați că **Echilibrat** este bifat.
- Apăsați **Postează diferența**. Odoo creează nota contabilă cu diferențele dintre soldurile lui și cele externe.
- Verificați nota pe pagina **Note contabile** ①.

![Sincronizarea postată, cu nota contabilă a soldurilor inițiale](images/sold_03_postat.png)

:::{important}
Dacă liniile nu sunt echilibrate, diferența ajunge în contul de echilibrare. Pe contul 121, ea este corectă numai dacă este egală cu profitul sau pierderea din balanța veche. Orice altă diferență este o greșeală.
:::

## 4. Comparați cu balanța veche

- Deschideți **Contabilitate → Raportare → Registre → Balanța de verificare** și alegeți aceeași dată.
- Comparați soldul fiecărui cont cu balanța din vechiul program, astfel încât orice diferență să fie lămurită înainte de primul document.
- Dacă găsiți o greșeală, apăsați **Resetare la ciornă** pe sincronizare, corectați linia și postați din nou.

## 5. Detaliați soldurile pe parteneri

Soldurile clienților și furnizorilor se aduc pe fiecare partener, altfel nu puteți urmări cine are de plătit.

- Creați câte o sincronizare pentru fiecare cont de terți, cu **Cont** completat și **Detaliu pe partener** bifat.
- La **Cont de echilibrare**, alegeți contul tehnic indicat de contabil, de exemplu **473**. Diferența merge acolo, deci **Echilibrat** rămâne nebifat.
- Adăugați câte o linie cu partenerul și soldul lui sau, la multe linii, importați-le dintr-un fișier Excel.
- După postare, verificați că suma partenerilor este egală cu soldul contului din balanță.

După sincronizarea generală, verificați că soldul contului tehnic este zero.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Firma are solduri în valută | Folosiți câte o linie pentru fiecare cont și monedă, iar la clienți și furnizori, și pentru fiecare partener. Completați **Monedă** și **Sumă în valută externă**: cu plus la sold debitor, cu minus la sold creditor. Soldul în lei rămâne în **Debit Extern** sau **Credit Extern**. |
| Facturile neplătite trebuie urmărite pe scadențe | Stabiliți cu echipa de implementare dacă aduceți facturile una câte una, în locul unui sold pe partener. |
| Butonul **Postează diferența** dă un mesaj despre o perioadă blocată | Data trecerii este într-o perioadă blocată. Contabilul decide dacă o deblochează. |
| Meniul lipsește | Funcția nu este instalată. Discutați cu echipa de implementare. |

## Articole conexe

- [Administrarea planului de conturi](plan-de-conturi.md)
- [Situații lunare, validare și blocarea perioadei](situatii-lunare-validare-si-blocarea-perioadei.md)

**Proces:** CB010
