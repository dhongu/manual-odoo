# Situațiile financiare anuale

Pentru o entitate mică, situațiile financiare anuale cuprind bilanțul prescurtat (F10), contul de profit și pierdere (F20) și notele explicative. Le însoțesc datele informative (F30), situația activelor imobilizate (F40), raportul administratorilor, propunerea de repartizare a profitului și declarația de răspundere a conducerii. Odoo calculează F10, F20 și o parte din F30 și produce fișierul XML pe care îl validați și îl depuneți. Semnarea și transmiterea se fac în afara Odoo.

Odoo generează deocamdată numai formularul pentru entități mici (S1003). Dacă firma este microentitate sau entitate mijlocie ori mare, completați formularul potrivit în afara Odoo. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

Exemplul folosește Compania Demo SRL, anul 2026: cifra de afaceri de 150.000 lei și profit net de 22.113 lei. Firma este în primul an de activitate, a ales formatul pentru entități mici și plătește impozit pe profit de 16%. Microentitatea este o categorie contabilă, după mărime, și nu este același lucru cu microîntreprinderea, care este un regim fiscal.

## Înainte de a începe

- Documentele anului sunt confirmate, extrasele sunt reconciliate, iar TVA, amortizarea și impozitul sunt înregistrate.
- Rezultatul anului precedent este trecut din contul 121 în contul 117.
- Facturile plătite sunt reconciliate cu plățile. Altfel, F30 le arată ca plăți restante.
- Compania are CUI, adresă cu județ și cod CAEN (în secțiunea **Declarații ANAF România** din setări).

Nota de [închidere a veniturilor și cheltuielilor](inchiderea-veniturilor-si-cheltuielilor-prin-contul-121.md) poate fi făcută înainte sau după generare. Contul de profit și pierdere nu o ia în calcul.

## 1. Completați datele de depunere

Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Situații financiare anuale România**. Aceste date nu reies din contabilitate, deci le completați o singură dată.

- Selectați **Formă de proprietate** ①.
- Completați **Administrator** ② și **Întocmitor** ③, cu numele și calitatea. Pentru calitățile de membru CECCAR completați și CIF-ul.
- Verificați **Categoria entității** ④. Completați și **Nr. Registrul Comerțului**, apoi salvați.

![Setările situațiilor financiare: proprietate, administrator, întocmitor și categoria entității](images/sfn_1.png)

Exportul se oprește dacă lipsește unul dintre aceste câmpuri sau codul CAEN.

## 2. Verificați bilanțul (F10)

Deschideți **Contabilitate → Raportare → Rapoarte de extras → Situații financiare anuale**.

- Alegeți data **31.12.2026** ①. Raportul se deschide la data curentă.
- Rămâneți pe **Cod 10 - Bilanț** ②.
- Comparați totalurile cu balanța de verificare, inclusiv **CAPITALURI - TOTAL | 51** ③.

![Bilanțul la 31.12.2026, cu data, fila Cod 10 și totalul capitalurilor](images/sfn_2.png)

**Atenție la TVA de recuperat (contul 4424).** Bilanțul nu o arată la **Creanțe**, ci o scade din **Datorii**. În exemplu, balanța are active de 268.500 lei, iar bilanțul arată 266.400 lei. Diferența de 2.100 lei este TVA de recuperat, iar datoriile apar cu 44.287 lei în loc de 46.387 lei. Bilanțul rămâne echilibrat, deci exportul nu vă avertizează. Nu faceți notă contabilă, ci corectați formularul înainte de depunere: măriți cu soldul contului 4424 creanțele, totalul activelor circulante și datoriile sub un an. În exemplu, creanțele devin 33.600 lei, activele circulante 218.500 lei, iar datoriile 46.387 lei. Activele circulante nete și capitalurile nu se schimbă. Validați apoi din nou.

Un avertisment galben apare dacă rezultatul din bilanț diferă de cel din contul de profit și pierdere. De obicei, rezultatul anului precedent a rămas în 121.

## 3. Verificați contul de profit și pierdere (F20)

- Deschideți fila **Cod 20 - Contul de profit și pierdere** ①.
- Verificați rezultatul net ②. În exemplu, veniturile de 150.000 lei minus cheltuielile de 123.675 lei și impozitul de 4.212 lei dau un profit de 22.113 lei.

![Contul de profit și pierdere pe 2026, cu profitul net](images/sfn_3.png)

Verificați în această filă. Meniul separat de profit și pierdere poate deschide altă variantă, cea pentru microentități.

## 4. Verificați datele informative (F30)

- Deschideți fila **Cod 30 - Date informative (pre-completare)** ① și desfășurați rândul de titlu.
- Citiți banda galbenă ②. Rândurile enumerate nu ajung în fișier, deci le completați manual în formularul ANAF.
- Citiți banda albastră ③. Rândurile enumerate ajung în fișier numai cu o parte din coloane.

![Datele informative, cu cele două benzi și butonul Completează rânduri manuale](images/sfn_4.png)

**Atenție la datorii.** Rândul „VIII. Datorii cu scadența sub 1 an” arată doar furnizorii, 31.000 lei. Lipsesc 15.387 lei, contribuții și impozite. Completați datoriile pe feluri, după balanța de verificare.

Plățile restante și scadențele sunt calculate după reconcilierile existente în momentul în care deschideți raportul. O plată primită în 2027 și reconciliată cu o factură din 2026 poate schimba cifrele, deci verificați-le față de situația de la 31 decembrie.

## 5. Completați rândurile manuale

Numărul de salariați, structura capitalului și cheltuielile de cercetare nu pot fi deduse din contabilitate.

- Apăsați **Completează rânduri manuale**, butonul ④ din imaginea de mai sus.
- Completați numărul mediu de salariați ① și numărul efectiv la 31 decembrie ②.
- Reveniți la listă și verificați că ambele valori au rămas salvate.

![Rândurile manuale, cu numărul mediu și numărul efectiv de salariați](images/sfn_5.png)

Fără salariați, ignorați avertismentul „Numărul mediu de salariați (F30 rd. 19) este 0”.

## 6. Generați fișierul, validați și depuneți

Reveniți pe fila **Cod 10 - Bilanț** și apăsați **Export depunere ANAF (set complet)** ①. Acesta este fișierul de depus. Butonul ② produce un fișier de lucru pentru un singur formular, care nu se depune.

![Cele două butoane de export de pe bilanț](images/sfn_6.png)

Înainte de export, Odoo verifică dacă totalurile se leagă între ele. Dacă nu, se oprește și enumeră regulile încălcate. Fișierul are formularele F10, F20 și F30. Formularul 40 este obligatoriu, dar nu intră în fișier, deci îl completați manual.

Fișierul duce coloana de la sfârșitul exercițiului. Verificați în formularul ANAF coloana de la începutul exercițiului. În primul an de activitate, ea este zero.

- Validați fișierul cu DUKIntegrator și cu validatorul de bilanț S1003, descărcat de pe site-ul ANAF.
- După aprobarea în adunarea generală, atașați la PDF-ul ANAF fișierul XML și arhiva zip cu documentele cerute de lege și cu prima pagină semnată.
- Semnați PDF-ul cu certificat digital calificat și depuneți-l pe e-guvernare.ro.
- Termenul pentru societăți a fost 31 mai inclusiv la exercițiul 2025. Verificați ordinul pentru exercițiul 2026 înainte de depunere.
- Păstrați fișierul și recipisa împreună cu dosarul anului.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Firma nu a avut nicio activitate de la înființare. | Depuneți [declarația de inactivitate](situatii-financiare-note-si-raport.md) în locul bilanțului. |
| Apare avertismentul despre categoria entității. | Verificați categoria. Fișierul S1003 nu este potrivit pentru microentități sau entități mari. |
| Exportul se oprește cu „Antetul depunerii ANAF e incomplet”. | Completați câmpurile enumerate în mesaj. |
| Ați modificat un document după export. | Generați din nou fișierul și validați-l din nou. |

## Articole conexe

- [Registrul-inventar anual](registru-inventar.md)
- [Note explicative, raportul administratorilor și declarația de inactivitate](situatii-financiare-note-si-raport.md)
- [Impozitul pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md)
- [Depunerea declarațiilor](depunere-declaratii.md)
