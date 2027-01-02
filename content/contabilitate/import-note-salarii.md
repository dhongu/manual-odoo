# Import note salarii

Importați în Odoo nota contabilă lunară de salarii dintr-un fișier al aplicației de salarizare. Nu reintroduceți liniile manual.

Folosiți importul numai dacă salariile se calculează în alt program. Dacă le calculați în Odoo, nu importați nota. Odoo creează nota din fluturași, iar importul ar înregistra salariile de două ori.

Importul nu completează declarația D112. Plata salariilor rămâne separată.

Ecranul apare numai dacă funcția de import este instalată.

## Înainte de a începe

- Aveți un jurnal de tip **Diverse** pentru salarii, de exemplu **Salarii**.
- Aveți conturile de contribuții ale lunii. Planul de conturi standard are pentru unele contribuții doar subconturi „reluate”. Stabiliți conturile prin politica contabilă.
- Pentru costul pe centre de cost, bifați **Contabilitate analitică** în **Contabilitate → Configurare → Setări**. Creați conturile analitice.
- Configurarea mapării cere drept de administrator în **Contabilitate**.

## 1. Verificați maparea și centrele de cost

Faceți acest pas la început și când apare un cont sau un centru de cost nou.

- Deschideți **Contabilitate → Contabilitate → Note Salarii → Configurare Mapare Conturi**.
- Deschideți configurarea, de exemplu **Mapare salarii**, sau creați una cu **Nou(ă)**.
- În pagina **Mapare conturi**, verificați **Cod extern** și **Cont Odoo** pentru fiecare simbol din fișier.
- Pentru un simbol lipsă, apăsați **Adăugă o linie**.

![Pagina Mapare conturi, cu codul extern, contul Odoo și adăugarea unei linii](images/ins_01_mapare_conturi.png)

În exemplu, contribuțiile lunii merg pe 431500, 431600, 444000 și 436000, iar salariile pe 641000 și 421000.

- Deschideți pagina **Mapare centre de cost**.
- Legați fiecare **Cod CC extern** din fișier de un **Cont analitic Odoo**.

![Pagina Mapare centre de cost, cu două coduri legate de conturile analitice](images/ins_02_mapare_centre_cost.png)

Dacă fișierul are un centru de cost care nu este în mapare, linia rămâne fără distribuție analitică.

:::{warning}
Dacă un simbol nu este în mapare, Odoo ia primul cont care începe cu acel simbol, fără mesaj. Un simbol scurt sau greșit poate ajunge astfel pe alt cont. Verificați conturile la pasul 3.
:::

## 2. Pregătiți și importați fișierul

Fișierul poate fi Excel, CSV, JSON, Saga sau WinMentor. Pentru un fișier Excel:

- Puneți datele pe foaia care este activă la salvare, cu antetul pe rândul 1.
- Folosiți coloanele **cont_debit**, **cont_credit** și **suma**. Acestea sunt obligatorii.
- Puteți adăuga **centru_cost**, **departament** și **descriere**. Alte coloane sunt ignorate.
- Scrieți numele coloanelor exact, fără spații în locul liniuței de subliniere. Literele mari nu contează.
- Scrieți suma fără separator de mii și fără „lei”. Zecimalele pot avea virgulă sau punct.
- Rândurile cu suma 0 sunt ignorate. Nu adăugați un rând de total.
- Scrieți **centru_cost** exact ca în mapare. Aici literele mari și mici contează.

**Descriere** devine eticheta liniei în nota contabilă. **Departament** se păstrează pe linie, dar nu repartizează costul.

Apoi importați fișierul:

- Deschideți **Contabilitate → Contabilitate → Note Salarii → Încarcă fișier salarii**.
- Încărcați **Fișier**. Verificați **Format fișier**; Odoo îl alege după extensie.
- Selectați **Jurnal**.
- La **Perioadă**, puneți mereu ultima zi a lunii de salarii. Odoo recunoaște un import dublu numai dacă data și jurnalul sunt aceleași.
- Selectați **Configurare mapare**.
- Apăsați **Importă**.

![Fereastra Import Notă Salarii, cu fișierul, formatul, jurnalul, perioada, maparea și butonul Importă](images/ins_03_incarcare_fisier.png)

Fără mapare, Odoo caută conturile numai după începutul codului și nu pune conturi analitice.

La Saga și WinMentor, nota primește ultima zi a lunii articolelor din fișier. Un fișier cu articole din mai multe luni este respins.

## 3. Verificați liniile importate

- În pagina **Linii notă salarii**, verificați **Cont Debit**, **Cont Credit**, **Sumă** și **Descriere**.
- Verificați **Distribuție analitică** pe liniile de salarii brute și de contribuția pentru muncă.
- Pentru codurile din fișier, afișați coloanele **Cod CC extern** și **Cod departament extern**.
- Cât timp documentul este **Schiță**, puteți corecta liniile.

![Documentul de import în starea Schiță, cu liniile debit și credit, distribuția analitică și butonul Validează](images/ins_04_linii_importate.png)

Mesajul **Notă echilibrată** arată că documentul are linii. El nu verifică dacă sumele sunt corecte.

## 4. Validați și contabilizați

- Apăsați **Validează**. Starea devine **Validat** și liniile nu se mai pot modifica.

![Documentul validat, cu butonul Contabilizează](images/ins_05_import_validat.png)

:::{warning}
**Contabilizează** postează direct nota contabilă.
:::

- Apăsați **Contabilizează**.
- Apăsați **Vezi nota contabilă**.

![Documentul contabilizat, cu butonul Vezi nota contabilă](images/ins_06_import_contabilizat.png)

Nota este în jurnalul de salarii, cu data perioadei. Fiecare rând din fișier devine o linie pe debit și una pe credit.

![Nota contabilă de salarii postată, cu liniile de salarii, contribuții și impozit](images/ins_07_nota_salarii.png)

În exemplu, notele sunt:

| Operațiune | Debit | Credit | Sumă (lei) |
|---|---|---|---|
| Salarii brute, administrație și producție | 641000 | 421000 | 10.000,00 |
| CAS reținut | 421000 | 431500 | 2.500,00 |
| CASS reținut | 421000 | 431600 | 1.000,00 |
| Impozit pe salarii | 421000 | 444000 | 650,00 |
| Contribuția asiguratorie pentru muncă | 646000 | 436000 | 225,00 |

Exemplul nu are deducere personală și nici sume netaxabile.

## 5. Verificați costul pe centre de cost

- Deschideți **Contabilitate → Contabilitate → Tranzacții → Elemente analitice**.
- Păstrați filtrul **Conturi de profit și pierdere**, pentru a vedea numai cheltuielile.
- Citiți **Valoare** pentru fiecare centru de cost.

![Elementele analitice, cu centrul de cost și valoarea fiecărei cheltuieli](images/ins_08_elemente_analitice.png)

:::{important}
Și linia de credit primește distribuția analitică. Fără filtrul de mai sus, totalul unui centru de cost iese zero.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul **Există deja un import contabilizat pentru perioada … în jurnalul …** | Luna este deja contabilizată. Ștergeți documentul nou sau anulați importul vechi. |
| Corectați o lună deja contabilizată. | Apăsați **Anulează**, apoi **Resetează la Schiță**. Corectați liniile, validați și contabilizați din nou. |
| Ați anulat importul. | Nota veche rămâne anulată. Noua contabilizare creează o notă cu număr nou. |
| Luna este blocată sau D112 este depusă. | Nu anulați nota veche. De regulă, stornați la data constatării, în același an, și depuneți o D112 rectificativă. Pentru un an închis, corecția se face de regulă prin contul 1174. |
| Fișierul are sume negative (stornări). | Odoo le înregistrează cu minus, pe aceleași conturi (stornare în roșu). Verificați nota. |
| Apare o eroare de citire a fișierului. | Verificați ca sumele să nu aibă separator de mii. La CSV, separați coloanele cu virgulă sau punct și virgulă. |
| Mesajul **Fișierul nu conține linii valide.** | Verificați antetul, foaia activă și sumele. |
| Mesajul **Contul debit '…' nu există în planul de conturi.** (sau **Contul credit**) | Adăugați simbolul în mapare. |
| Mesajul **Nu există linii de importat.** | Importați din nou fișierul. |

**Proces:** CB033
