# Vectorul fiscal și fișa pe plătitor din SPV

Două documente din SPV arată cum vede ANAF firma dumneavoastră. **Vectorul fiscal** spune ce declarații trebuie să depuneți și cât de des. **Fișa pe plătitor** spune ce sume aveți de plată, ce a rămas restant și ce accesorii s-au calculat. În Odoo, al doilea document se numește **Fișa pe rol**.

Odoo le cere prin calculatorul la care este conectat certificatul digital și le păstrează lângă contabilitate. Astfel observați din timp o declarație nedepusă, o periodicitate greșită sau o plată care nu a stins obligația corectă. Informațiile sunt numai pentru verificare: Odoo nu face note contabile și nu modifică declarațiile pe baza lor.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră. La primele folosiri, comparați datele din Odoo cu documentele din SPV. Documentul din SPV este cel care contează.

## Înainte de a începe

- Certificatul digital are acces în SPV pentru firmă.
- Stația cu Terrabit Connect este înregistrată și pornită, după pașii din [Conectarea la ANAF](../administrare/conectare-anaf.md). Tokenul SPV folosit la e-Factura nu este suficient.
- Codul fiscal al companiei este completat.
- Pentru a cere datele aveți drept de administrator în **Contabilitate**. Ceilalți contabili pot doar să le citească.

## 1. Cereți datele

- Deschideți **Contabilitate → Configurare → Stație ANAF** și alegeți stația.
- Apăsați **Descarcă vector + fișă rol** ①. Nu apare niciun mesaj, dar numărul de la **Joburi** ② crește.

![Stația cu butonul Descarcă vector + fișă rol și numărul de joburi](images/sfs_01_statie.png)

- Deschideți **Contabilitate → Configurare → Joburi TC** și căutați cererea cu tipul **Status fiscal (vector + fișă rol)** ①.
- Verificați starea ②. La **Finalizat**, datele sunt în Odoo. La **În așteptare**, stația nu a preluat încă cererea. La **Eroare**, deschideți cererea și citiți motivul.

![Cererea de status fiscal în starea Finalizat](images/sfs_02_job.png)

Starea **Finalizat** arată că stația a răspuns, nu că răspunsul era complet. Verificați întotdeauna data descărcării, la pașii următori. Administratorul poate porni și descărcarea zilnică automată, care este oprită implicit.

## 2. Verificați vectorul fiscal

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Vector fiscal**.
- Parcurgeți obligațiile ①, declarația asociată ② și **Periodicitate** ③.
- Verificați **Ultima descărcare** ④. Dacă data este veche, reluați pasul 1.

![Vectorul fiscal cu TVA lunar, impozit micro și salarii trimestriale](images/sfs_03_vector.png)

Comparați lista cu ce pregătiți efectiv:

| Ce comparați | Ce căutați |
|---|---|
| Fiecare rând cu [depunerile electronice](depunere-declaratii.md) | O declarație pentru fiecare perioadă, acceptată de ANAF |
| Periodicitatea TVA cu [decontul de TVA](decontul-de-tva-d300-generare-verificare-si-depunere.md) | Aceeași perioadă, lunară sau trimestrială |
| Regimul de impozit cu setarea companiei | [Impozit micro](impozit-micro.md) sau [impozit pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md), nu amândouă |
| Salariile cu D112 | Aceeași periodicitate și nicio lună lipsă |

**Declarație** este o asociere orientativă, făcută de Odoo după tipul obligației. Unele declarații nu apar ca rând separat, deci vectorul nu înlocuiește calendarul dumneavoastră de declarații. De exemplu, impozitul pe profit este asociat cu D101, deși plățile din cursul anului se declară prin [D100](declaratia-100.md).

## 3. Urmăriți obligațiile închise

Dacă o obligație nu mai apare într-o descărcare nouă, Odoo o arhivează. Pentru a o vedea:

- Scoateți filtrul **În vigoare** din căutare și alegeți filtrul **Arhivat** ①.
- Citiți **Valabil până la** ②.

![Obligația pentru nerezidenți, arhivată la 2 ianuarie 2027](images/sfs_04_arhivat.png)

Data este cea a descărcării în care obligația a lipsit, nu data legală a scoaterii din evidență. Pe aceasta o găsiți în documentul din SPV sau în declarația 700 depusă.

:::{important}
Dacă toate obligațiile dispar odată, răspunsul primit a fost probabil incomplet. Nu trageți concluzia că firma nu mai are obligații. Verificați în SPV și cereți datele din nou.
:::

Când se schimbă numai periodicitatea, Odoo înlocuiește valoarea veche și nu păstrează istoricul ei. Înainte de o schimbare, salvați documentul din SPV.

## 4. Citiți fișa pe rol

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Fișa pe rol**.
- În căutare, la **Grupează după**, alegeți **Data snapshot**, apoi **Zi**.
- Deschideți grupul celei mai recente descărcări ① și citiți **Sumă de plată** ②, **Restanță** ③ și **Accesorii** ④.

![Fișa pe rol grupată pe zile, cu restanța de TVA de 1.500 lei și accesoriile de 5 lei](images/sfs_05_fisa.png)

Fiecare descărcare adaugă o fotografie nouă, iar cele vechi rămân. În exemplu, TVA de 1.500 lei pentru noiembrie era de plată la 10 decembrie. La 2 ianuarie a trecut la restanță și are accesorii de 5 lei. Termenul a fost 21 decembrie, nu 25.

:::{important}
Totalul din josul listei adună toate descărcările. În exemplu arată 3.005 lei, pentru că numără de două ori aceeași TVA, deși la 2 ianuarie totalul este 1.505 lei. Folosiți numai totalul grupului.
:::

**Total datorat** adună cele trei coloane. Comparați-l cu documentul din SPV. Dacă suma de plată din document include deja restanța, totalul din Odoo o numără de două ori.

Odoo păstrează o singură fotografie pe zi. O a doua descărcare în aceeași zi nu actualizează sumele, deci după o plată verificați a doua zi sau mai târziu.

## 5. Comparați cu soldurile din contabilitate

- Deschideți **Contabilitate → Raportare → Registre → Balanța de verificare** și alegeți data descărcării.
- Comparați fiecare creanță cu soldul contului ei: TVA de plată ① și impozitul pe dividende ②.

![Balanța cu soldurile 442310 de 5.700 lei și 446200 de 1.600 lei](images/sfs_06_balanta.png)

| Obligația | Fișa pe rol | Contabilitate | Diferența |
|---|---|---|---|
| TVA | 1.505 lei | 442310: 5.700 lei | 4.195 lei |
| Impozit pe dividende | 0 | 446200: 1.600 lei | 1.600 lei |

Diferența la TVA se explică astfel:

- 4.200 lei sunt TVA pentru decembrie. Datoria este înregistrată, dar decontul se depune în ianuarie, deci ANAF nu o cunoaște încă.
- 5 lei sunt accesoriile, pe care contabilitatea nu le are încă: 1.500 lei × 0,03% pe zi × 12 zile, rotunjit la leu.
- Rămân 1.500 lei, TVA pentru noiembrie, care apare la fel în ambele părți.

Așadar, 5.700 − 4.200 + 5 = 1.505 lei.

Impozitul de 1.600 lei este pentru dividende plătite în decembrie. [Declarația 100](declaratia-100.md) se depune până la 25 ianuarie, deci ANAF nu cunoaște suma la 2 ianuarie. Ea apare în fișă numai după ce declarația este depusă și prelucrată.

O diferență explicată nu cere nicio corecție, ci doar urmărire. În exemplu, plătiți restanța de 1.500 lei și accesoriile, după ce verificați în SPV suma lor la zi.

Accesoriile le înregistrați pe baza deciziei ANAF, nu a fișei, pe cheltuiala cu penalitățile (658100) și în creditul contului pentru alte datorii față de buget (448110).

Dacă diferența nu se explică, verificați pe rând:

- perioada și starea ultimei declarații depuse;
- plățile din [extrasul de cont](importul-extraselor-bancare.md): contul de trezorerie, codul fiscal și data;
- declarațiile rectificative care nu au fost înregistrate și în contabilitate;
- compensările sau rambursările de TVA în curs.

## 6. Corectați un vector care nu corespunde

Aflați întâi cine are dreptate: situația firmei, setarea din Odoo sau evidența ANAF.

| Ce găsiți | Ce faceți |
|---|---|
| Situația firmei s-a schimbat, dar ANAF nu știe. | Depuneți [declarația 700](declaratia-700.md). Până la prelucrarea ei, verificați în ce regim declarați. |
| Vectorul este corect, dar Odoo folosește altă perioadă. | Corectați periodicitatea din Odoo și verificați declarațiile deja depuse. |
| Ați depus declarația 700, dar vectorul a rămas vechi. | Citiți recipisa și cereți din nou datele. Dacă nu s-a schimbat nimic, trimiteți o solicitare organului fiscal, cu numărul recipisei. |
| O obligație apare în vector, deși firma nu o mai are. | Scoateți-o din evidență prin declarația 700. Până la data scoaterii, obligația de declarare rămâne, chiar dacă nu aveți sume de plată. |

În exemplu, firma vrea D112 lunar din ianuarie 2027, iar vectorul arată **Trimestrial**. Pregătiți declarația 700, iar după prelucrare verificați că rândul arată **Lunar**.

Administratorul poate modifica rândurile direct în Odoo, dar aceasta nu schimbă nimic la ANAF, iar următoarea descărcare înlocuiește valorile.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Cererea rămâne **În așteptare**. | Porniți calculatorul și Terrabit Connect, apoi verificați **Văzut ultima dată** pe stație. |
| Cererea este **Finalizat**, dar data descărcării nu s-a schimbat. | Răspunsul nu a putut fi citit. Descărcați documentul din SPV și trimiteți situația consultantului. |
| Aveți mai multe companii. | Alegeți compania din dreapta sus. Fiecare are stația, vectorul și fișa ei. |
| Căutați numai datoriile restante. | În **Fișa pe rol**, folosiți filtrul **Cu restanțe** și citiți numai ultima dată. |
| O plată făcută ieri apare încă restantă. | Așteptați prelucrarea ei și comparați din nou. Păstrați ordinul de plată. |

## Articole conexe

- [Declarația 700: modificarea vectorului fiscal](declaratia-700.md)
- [Conectarea la ANAF](../administrare/conectare-anaf.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
- [Declarația 100 și rectificarea ei](declaratia-100.md)
- [Verificarea declarațiilor](audit-declaratii.md)
