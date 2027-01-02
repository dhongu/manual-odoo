# Declarația 700: modificarea vectorului fiscal

Vectorul fiscal este lista obligațiilor pentru care firma este înregistrată la ANAF, fiecare cu periodicitatea ei. Când situația firmei se schimbă, de exemplu angajați primul salariat sau treceți la declararea lunară a salariilor, anunțați ANAF prin declarația 700. Nu este o declarație periodică: o depuneți numai când apare o schimbare.

Odoo păstrează cererea, verifică forma ei și generează fișierul XML. Nu o depune singur și nu schimbă setările contabile ale firmei. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Ce puteți cere din Odoo

Formularul ANAF are mai multe secțiuni decât ecranul din Odoo. Verificați întâi unde se încadrează schimbarea dumneavoastră.

| Schimbarea | Unde o completați |
|---|---|
| Salarii și contribuții: luare în evidență, scoatere sau altă periodicitate | În Odoo, secțiunea D |
| Accize, redevențe și alte taxe | În Odoo, secțiunea F. Excepție: luarea în evidență a codului 712 cere un cod CAEN, pe care Odoo nu îl exportă. Folosiți formularul ANAF. |
| Trecerea la TVA la încasare | În Odoo, secțiunea B |
| Scoaterea din evidență a impozitului pentru drepturi de autor sau contracte sportive | În Odoo, secțiunea E |
| Luarea în evidență a acelorași obligații din secțiunea E | Pe formularul ANAF |
| Perioada fiscală de TVA, din trimestru în lună sau invers | Pe formularul ANAF, subsecțiunea B.II |
| Înregistrarea în scopuri de TVA sau anularea ei, renunțarea la TVA la încasare | Pe formularul ANAF, secțiunea B |
| Impozit pe profit sau pe veniturile microîntreprinderilor | Pe formularul ANAF, secțiunea C |

:::{warning}
Nu folosiți bifa **Schimbare perioadă fiscală TVA** pentru a trece de la TVA trimestrial la TVA lunar. În fișier, ea completează subsecțiunea B.III, adică opțiunea de a aplica TVA din țara clientului la vânzările la distanță și la serviciile electronice către persoane fizice din UE. Opțiunea se aplică cel puțin doi ani calendaristici. Vedeți [Regimul OSS](oss.md).
:::

## Înainte de a începe

- Aveți drept de administrator în **Contabilitate**. Ceilalți contabili pot doar să citească declarațiile.
- Compania are cod fiscal, adresă și județ.
- În **Contabilitate → Configurare → Setări**, secțiunea **Declarații ANAF România**, câmpul **Întocmit de** este completat. Scrieți numele persoanei în ordinea nume, prenume, iar pe contact completați funcția, telefonul și e-mailul.
- Știți ce este înregistrat acum la ANAF. Vedeți [Vectorul fiscal și fișa pe plătitor](situatia-fiscala.md).

## Exemplul folosit

Compania Demo SRL depune D112 trimestrial și vrea să treacă la depunerea lunară din ianuarie 2027. Firma are perioada fiscală de TVA luna, pentru că în 2026 a făcut o achiziție intracomunitară, și vrea să aplice TVA la încasare de la 1 februarie 2027. Cifra de afaceri din 2026 este 450.000 lei. Ambele cereri intră în aceeași declarație.

| Cererea | Termenul |
|---|---|
| Opțiunea pentru D112 lunar | 31 ianuarie inclusiv. În 2027 este duminică, deci depuneți până vineri, 29 ianuarie. |
| Opțiunea pentru TVA la încasare | Data de 20 inclusiv a lunii dinaintea perioadei fiscale din care aplicați sistemul. În exemplu: 20 ianuarie 2027. |
| Celelalte modificări, dacă legea nu prevede alt termen | 15 zile de la producerea modificării |

Pentru o declarație comună, respectați termenul cel mai apropiat.

## 1. Creați cererea

- Deschideți **Contabilitate → Raportare → Declarații ANAF → D700 Vector fiscal** și apăsați **Nou(ă)**.
- Completați **Data cererii** ①. În fișier ajung luna și anul.
- Verificați **Tip contribuabil** ②. Pentru o societate comercială românească rămâne 010.
- La **Tip declarație** ③, păstrați **2 — Mențiuni**. **3 — Radiere** se folosește la radierea înregistrării fiscale a firmei, nu la scoaterea unei singure obligații.
- Lăsați **Semnat de** ④ gol dacă semnează persoana din setări.

![Antetul declarației 700, cu data cererii, tipul contribuabilului, tipul declarației și semnatarul](images/d70_01_antet.png)

Dacă firma nu este de tip 010, alegeți după codul formularului cu care s-a înregistrat la ANAF, nu după descrierea din listă. De exemplu, 015 este formularul nerezidenților fără sediu permanent, deși Odoo îl descrie altfel.

## 2. Completați opțiunea pentru TVA la încasare

Completați acest pas numai dacă cereți intrarea în sistem. Cele trei date au înțelesuri diferite, pe care etichetele nu le arată.

- Bifați **TVA la încasare** ①.
- În **Data TVA la încasare** ② și **Data TVA la încasare 2** ③, scrieți începutul și sfârșitul perioadei pentru care declarați cifra de afaceri: 01.01.2026 și 31.12.2026.
- În **Data TVA la încasare 3** ④, scrieți data de la care aplicați sistemul: 01.02.2027.
- Completați **Cifră de afaceri** ⑤ pentru perioada declarată: 450.000 lei.

![Opțiunea TVA la încasare, cu perioada cifrei de afaceri, data de aplicare și suma](images/d70_02_tva_incasare.png)

Data de aplicare este prima zi a unei perioade fiscale. La TVA lunar, cererea depusă până la 20 ianuarie produce efecte de la 1 februarie. La TVA trimestrial, cererea depusă până la 20 martie produce efecte de la 1 aprilie.

Odoo nu compară cifra de afaceri cu plafonul. Cifra de afaceri din 2026 nu trebuie să depășească 5.000.000 lei, iar cea din 2027, până la data cererii, 5.500.000 lei.

Lăsați nebifate **B.I**, **B.II**, **B.VII** și **B.VIII**. Ele cer date pe care Odoo nu le are, deci exportul se oprește cu un mesaj.

## 3. Completați obligațiile

În tabelul **Obligații fiscale (secțiunile D / E / F)** apăsați **Adăugă o linie** și completați câte un rând pentru fiecare cod. D112 cuprinde patru obligații, așa că schimbarea periodicității cere patru rânduri: 602, 412, 432 și 480.

- Alegeți secțiunea, apoi codul ① din coloana ei.
- Alegeți **Periodicitate** ②: **06 — Lunar, prin opțiune**.
- Completați **Valabil de la** ③ cu 01.01.2027 și **Valabil până la** ④ cu 31.12.2026.
- Bifați **Modificare** ⑤.

![Cele patru obligații din secțiunea D, cu periodicitatea lunară și bifa Modificare](images/d70_03_obligatii.png)

Datele par inversate, dar așa cere formularul: regimul vechi se închide la 31 decembrie, iar cel nou începe în ziua următoare. Forma rândului depinde de operație:

| Operația | Periodicitate | Valabil de la | Valabil până la | Modificare |
|---|---|---|---|---|
| Luare în evidență | Da (la F rămâne goală) | Da | Gol | Nu |
| Scoatere din evidență | Gol | Gol | Da | Nu |
| Altă periodicitate, numai la secțiunea D | Periodicitatea nouă | Da | Ziua dinainte | Da |

De exemplu, dacă firma angajează primul salariat la 1 februarie 2027, adăugați aceleași patru coduri, cu **Valabil de la** 01.02.2027, fără **Modificare**. Alegeți **02 — Trimestrial** dacă firma se încadrează la declararea trimestrială și **07 — Lunar, conform legii** dacă nu se încadrează. La declararea trimestrială se încadrează firmele care în anul anterior au avut în medie sub 3 salariați. Pentru plătitorii de impozit pe profit se cer și venituri de până la 100.000 euro în acel an.

La schimbarea periodicității, **Valabil până la** este ultima zi a regimului vechi. La scoatere, data ajunge în formular la „Scoatere din evidență începând cu data de”. După acest text, ea este prima zi în care obligația nu mai există. Confirmați data cu organul fiscal înainte de depunere.

## 4. Exportați și corectați erorile

- Apăsați **Exportă XML**. Dacă lipsește ceva, Odoo arată toate erorile odată ① și nu creează fișierul.
- Apăsați **Închide**, corectați și exportați din nou.

![Fereastra cu două erori: cifra de afaceri lipsă și data de sfârșit lipsă la obligația 602](images/d70_04_erori.png)

După un export reușit:

- Fișierul descărcat cu **Exportă XML** ① rămâne și în **Fișier XML D700** ③. Reîncărcați pagina dacă nu îl vedeți.
- Apăsați **Confirmă**. Declarația trece în starea **Confirmată** ②, iar câmpurile nu se mai pot modifica.

![Declarația confirmată, cu fișierul XML generat](images/d70_05_export.png)

Confirmarea nu verifică declarația și nu înseamnă depunere. Dacă găsiți o greșeală, apăsați **Resetează la ciornă**, corectați și exportați din nou, altfel rămâne fișierul vechi.

## 5. Validați și citiți formularul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Depuneri electronice** și apăsați **Nou(ă)**.
- La **Tip declarație** ①, alegeți D700 și completați perioada.
- Încărcați fișierul XML în **Fișier depunere** ② și salvați.
- Apăsați **Validare DUK** ③ sau validați fișierul direct în DUKIntegrator.

![Depunerea D700 cu fișierul atașat și butonul Validare DUK](images/d70_07_depunere.png)

Validatorul verifică forma, nu intenția. De aceea citiți și formularul PDF pe care îl creează și urmăriți textul oficial: perioada și cifra de afaceri ①, data de aplicare ②, datele ③, periodicitatea ④ și codurile ⑤.

![Formularul 700 creat de programul ANAF, cu secțiunile B.IV și D completate](images/d70_06_formular.png)

Avertismentul „Formularul urmeaza sa fie prelucrat la organul fiscal competent” este normal.

:::{important}
Verificați și prima pagină a formularului. Adresa firmei apare la „Adresa reprezentanta”, iar întrebarea despre contabilitatea ținută pe bază de contract rămâne fără răspuns. Dacă aceste date nu corespund situației firmei, completați cererea pe formularul ANAF și folosiți declarația din Odoo ca model.
:::

Semnarea, depunerea și recipisa sunt descrise în [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md).

## 6. Actualizați Odoo după acceptare

- Citiți recipisa, apoi verificați [vectorul fiscal](situatia-fiscala.md) după ce ANAF a prelucrat cererea.
- La data intrării în vigoare, schimbați setările din Odoo. Pentru TVA la încasare, urmați [TVA la încasare](tva-incasare.md).
- Depuneți declarațiile după noua periodicitate. În exemplu, D112 pentru ianuarie 2027 are termenul 25 februarie 2027.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Validatorul respinge o cifră de afaceri între 4.500.000 și 5.000.000 lei. | La 2 ianuarie 2027, validatorul folosea încă plafonul vechi. Actualizați-l, iar dacă eroarea persistă, completați cererea pe formularul ANAF. |
| „B.IV: a doua dată trebuie să fie ulterioară primei…”, deși datele sunt corecte. | Comparația începe cu ziua din lună. Folosiți anul calendaristic întreg, 01.01–31.12. |
| PDF-ul nu se creează pentru o obligație nouă din secțiunea E. | Periodicitățile din Odoo nu se potrivesc cu formularul. Completați secțiunea pe formularul ANAF. |
| „codul … nu este permis pentru tipul de contribuabil…”. | Verificați codul și **Tip contribuabil**. Mesajul arată tipurile permise. |
| Aveți TVA trimestrial și în anul precedent ați rămas sub plafonul de 100.000 euro, fără achiziții intracomunitare. | Depuneți până la 25 ianuarie mențiunea privind cifra de afaceri, pe formularul ANAF, subsecțiunea B.II. |
| Aveți TVA trimestrial și faceți o achiziție intracomunitară de bunuri. | Perioada devine lunară. Depuneți mențiunea pe formularul ANAF în cel mult 5 zile lucrătoare de la sfârșitul lunii în care intervine exigibilitatea. Vedeți și [D390](d390-declaratie-recapitulativa-ue.md). |

## Articole conexe

- [Vectorul fiscal și fișa pe plătitor din SPV](situatia-fiscala.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
- [TVA la încasare](tva-incasare.md)
