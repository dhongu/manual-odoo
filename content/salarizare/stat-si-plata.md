# Statul de plată și plata salariilor prin bancă

După validarea fluturașilor, tipăriți statul de plată și pregătiți fișierul pe care îl încărcați în aplicația băncii.

## Înainte de a începe

- Lotul de fluturași este validat, în starea **Efectuat**.
- Aveți drept de utilizator în aplicația **Stat de plată**.
- Fiecare angajat plătit prin bancă are contul bancar completat pe fișa sa.

## 1. Alegeți raportul

- Deschideți **Stat de plată → Raportare → Stat de plată (RO)**.
- Selectați **Tipul raportului** și **Lot de fluturași**. Fără lot, completați anul și luna.
- Apăsați **Tipărește** pentru PDF sau **Exportă XLSX** pentru foaia de calcul.

![Fereastra Stat de plată (RO), cu tipul raportului, lotul și butoanele Tipărește și Exportă XLSX](images/stat_01_fereastra.png)

Puteți filtra pe **Departamente** și pe **Puncte de lucru**. Raportul cuprinde fluturașii validați și plătiți. Ciornele apar numai cu bifa **Include fluturașii în ciornă**.

## 2. Verificați statul de plată

Statul are un rând pentru fiecare salariat, cu brutul, indemnizația FNUASS, contribuțiile, deducerea și impozitul. Urmează reținerile, netul, avansul, restul de plată și semnătura.

![Statul de plată pe ianuarie 2027, cu trei salariați și rândul de totaluri](images/stat_02_pdf_stat.png)

- Comparați numărul de rânduri cu numărul fluturașilor din lot.
- Comparați totalul coloanei **Net** cu netul lotului.

Coloana **Alte rețineri** cuprinde, de exemplu, popririle. **Deducere personală** nu se scade din brut, deoarece reduce doar baza impozitului.

Persoana care întocmește statul îl semnează, pentru confirmarea calculelor. La plata în numerar, salariatul semnează în coloana **Semnătură**. La plata prin bancă, dovada este extrasul de cont.

Păstrați statele de plată 5 ani, calculați de la 1 iulie a anului următor.

## 3. Verificați recapitulația și sporurile

- Selectați **Tipul raportului** → **Recapitulație pe reguli**.
- Comparați totalurile cu nota contabilă a salariilor. Reținerile apar cu semnul minus.

![Recapitulația pe reguli, cu categoria, numărul de salariați și totalul fiecărei reguli](images/stat_03_pdf_recapitulatie.png)

Tipul **Sporuri și rețineri** arată sumele fiecărui salariat, pe coloane. Salariații fără astfel de sume nu apar.

![Centralizatorul de sporuri și rețineri, cu sporul de vechime, concediul de odihnă și popririle](images/stat_04_pdf_sporuri.png)

## 4. Generați fișierul băncii

- Deschideți **Stat de plată → Fluturași de salariu → Loturi de plată**.
- Pe lot, apăsați **Plătește**.

![Lista loturilor de plată, cu butonul Plătește al lotului ian. 2027](images/stat_05_lot_plateste.png)

- La **Mod**, selectați formatul băncii, de exemplu **Banca Transilvania: BT GO (CSV)**.
- Verificați **Data plății** și **Explicația plății**.
- Păstrați bifa **Doar angajații acestei bănci** și apăsați **Descarcă**.

![Fereastra Plătește, cu formatul băncii, data, explicația, bifa și butonul Descarcă](images/stat_06_fereastra_banca.png)

Cu bifa activă, fișierul cuprinde numai conturile deschise la banca formatului. Fișierul are numele angajaților, conturile, sumele și explicația plății.

Sunt disponibile formate pentru BT, BRD, BCR, ING, CEC, Raiffeisen, UniCredit, OTP și Alpha Bank. La BCR alegeți și **Contul plătitor**, un cont bancar al firmei.

## 5. Încărcați fișierele în aplicația băncii

- Deschideți fișierul descărcat și adunați sumele.
- Comparați suma cu restul de plată al acelor salariați din stat.
- Încărcați fișierul în aplicația băncii și aprobați plata acolo.

Odoo nu trimite fișierul la bancă. Pentru altă bancă, reluați pasul 4 cu formatul ei.

:::{warning}
Lotul păstrează un singur fișier, iar fiecare generare îl înlocuiește. Descărcați fiecare fișier înainte de următorul.
:::

![Lotul cu butonul de descărcare a ultimului fișier generat](images/stat_07_lot_fisier.png)

## 6. Marcați lotul ca plătit

După ce banca execută plățile, marcați lotul.

:::{important}
Fereastra se poate deschide cu modul **CSV**. În acest mod, marcarea înlocuiește fișierul băncii cu un CSV general.
:::

- Pe lot, apăsați **Plătește**.
- La **Mod**, selectați **Manually** (plată manuală), apoi apăsați **Marcați ca plătit**.

![Fereastra Plătește cu modul Manually și butonul Marcați ca plătit](images/stat_08_marcati_platit.png)

Lotul și fluturașii trec în starea **Plătit**. Marcarea nu creează nota plății, pe care contabilul o înregistrează din extrasul de cont. Nota este 421 = 5121 pentru salariu și 423 = 5121 pentru indemnizația din FNUASS.

![Lotul ian. 2027 în starea Plătit](images/stat_09_lot_platit.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| **Nu există fluturași pentru filtrele alese.** | Validați fluturașii sau lărgiți filtrele. |
| **Niciun angajat nu are cont la banca formatului ales.** | Selectați alt format sau debifați **Doar angajații acestei bănci**. |
| **Conținutul fișierului** arată 0 plăți | Generați fișierul și verificați rândurile din el. |
| Un salariat lipsește din fișier | Verificați contul bancar de pe fișa lui și banca formatului. |
| Numele fișierului XLSX arată altă lună | Verificați titlul din fișier, care numește lotul ales. |
| Antetul coloanei de poprire arată un singur dosar | Coloana adună sumele tuturor salariaților cu poprire. |

Sumele reținute din popriri nu intră în fișierul de salarii. Virați-le separat, executorului sau creditorului, după articolul [Popriri pe salarii](popriri.md).
