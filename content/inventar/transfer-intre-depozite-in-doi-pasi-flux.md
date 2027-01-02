# Transfer între depozite în doi pași: fluxul de lucru

Acest articol arată cum mutați marfa după ce ați făcut configurarea din articolul [Transfer între depozite în doi pași](transfer-intre-depozite-in-doi-pasi.md). În exemplu mutați 2 bucăți din **Depozit Cluj-Napoca** în **Depozit București**.

## Înainte de a începe

- Ruta de aprovizionare și tipul **Transfer către depozite** sunt configurate.
- Produsul are stoc în depozitul central.

## 1. Porniți reaprovizionarea

- Deschideți produsul din **Inventar → Produse → Produse**.
- Apăsați rotița de lângă nume, apoi **Reaprovizionare**.

![Meniul de acțiuni al produsului, cu opțiunea Reaprovizionare](images/tdp_06_meniu_reaprovizionare.png)

Completați fereastra în această ordine:

- **Depozit**: depozitul care primește marfa;
- **Traseul preferat**: ruta de aprovizionare a aceluiași depozit;
- **Cantitate**: cantitatea de mutat.

Apoi apăsați **Confirmă**.

![Fereastra de reaprovizionare cu depozitul, traseul, cantitatea și Confirmă](images/tdp_07_fereastra_reaprovizionare.png)

:::{warning}
Când schimbați depozitul, **Cantitate** revine la 1. **Traseul preferat** nu se schimbă singur, deci un traseu greșit trimite marfa în alt depozit.
:::

Titlul ferestrei apare în engleză. Odoo afișează numărul recepției create și creează și transferul de ieșire.

## 2. Deschideți documentul de lucru

- Deschideți **Inventar → Imagine de ansamblu**.
- Gestionarul central apasă **Procesare** pe cardul **Transfer către depozite**.
- Gestionarul destinatar folosește cardul **Recepții** al depozitului său.

![Cardul Transfer către depozite, cu butonul Procesare](images/tdp_08_imagine_ansamblu.png)

## 3. Validați ieșirea din depozitul central

- Deschideți transferul **DepCJ/TR/…**, aflat în starea **Pregătit**.
- Verificați **Locația sursă** și **Locația destinație**.
- Pregătiți avizul de însoțire și, dacă este necesar, codul UIT.
- Când marfa pleacă, apăsați **Validează**.

![Transferul de ieșire în starea Pregătit, cu locațiile și Validează](images/tdp_09_iesire_pregatit.png)

Transferul trece în **Efectuat**. Marfa a ieșit din stocul central și se află în tranzit.

## 4. Recepționați la destinație

Până la validarea ieșirii, recepția stă în starea **În așteptarea altei operații**, cu **Cantitate** 0.

![Recepția în așteptarea ieșirii, cu cantitatea 0](images/tdp_10_receptie_asteptare.png)

:::{important}
Odoo nu blochează o recepție cu cantitatea completată manual. Validați recepția numai după ieșirea din depozitul central.
:::

- După ieșire, recepția trece în **Pregătit**, cu cantitatea completată.
- La sosirea mărfii, verificați produsele și apăsați **Validează**.

![Recepția în starea Pregătit, cu cantitatea și Validează](images/tdp_11_receptie_pregatit.png)

Recepția trece în **Efectuat**, iar marfa intră în stocul destinației.

## 5. Urmăriți marfa din tranzit

- Deschideți **Inventar → Raportare → Locații**.
- Ștergeți filtrul **Locații Interne**.
- Selectați filtrul **Locații tranzit**.

![Raportul Locații, filtrat pe tranzit, cu 2 bucăți pe drum](images/tdp_12_stoc_tranzit.png)

Marfa din tranzit nu apare în stocul niciunui depozit, deci nu o puteți vinde sau rezerva de acolo.

## Variantă: transfer creat manual

Puteți porni mutarea și fără reaprovizionare:

- Creați un transfer cu tipul **Transfer către depozite**.
- La **Contact**, selectați adresa depozitului destinatar, apoi adăugați produsele.
- Apăsați **Validează**.

:::{important}
Odoo nu creează singur recepția. Creați-o manual, după plecarea mărfii:
:::

- Creați un transfer cu tipul **Recepții** al depozitului destinatar.
- La **Locația sursă**, selectați **Tranzit inter-depozit**.
- Adăugați aceleași produse și cantități.
- La sosirea mărfii, apăsați **Validează**.

## Funcție opțională: butonul Creare transfer

Acest buton apare numai dacă funcția este instalată la dumneavoastră. Folosiți-l pentru mutări printr-o locație de tranzit proprie, fără rută de aprovizionare.

- Creați o locație de tip tranzit, de exemplu **Tranzit Cluj - București**.
- Creați un tip de operație de ieșire, cu **Transfer în două etape** = **Livrare**.
- Creați un tip de operație în depozitul destinatar, cu **Transfer în două etape** = **Recepție**.

Pe transferul de ieșire în starea **Pregătit**:

- Verificați **Tip operație** și apăsați **Creare transfer**.

![Transferul de ieșire cu butonul Creare transfer](images/tdp_13_buton_creare_transfer.png)

- Selectați tipul de recepție și apăsați **Confirmare**.

![Fereastra Creare transfer, cu tipul de operație de recepție](images/tdp_14_asistent_creare_transfer.png)

- Validați ieșirea, apoi recepția, ca în pașii 3 și 4.

Recepția copiază cantitățile din momentul creării. Modificările făcute apoi pe ieșire nu trec pe recepție.

:::{important}
Nu folosiți butonul pe tranzitul rutei de aprovizionare. Reaprovizionarea creează acolo și recepția, deci apar două recepții pentru aceeași marfă.
:::

Cu opțiunea **Creează transferul secundar automat** pe tipul de ieșire, recepția apare la validare. Completați atunci **Contact** cu adresa depozitului destinatar.

## Verificări rapide

- Fiecare depozit aprovizionat are depozitul central la **Reaprovizionare din**.
- Pe fiecare rută, prima regulă folosește tipul **Transfer către depozite**.
- După ieșire, marfa apare în tranzit, iar după recepție tranzitul revine la zero. La fel și contul de transfer, dacă îl folosiți.
- Livrările către clienți își păstrează numerotarea continuă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul „Alertă de probleme de transfer! Validarea unui transfer de cantitate zero? …” | Marfa nu a plecat încă. Așteptați validarea ieșirii. |
| Ieșirea apare cu seria livrărilor către clienți. | Completați **Tip operație** pe regula de ieșire a rutei. |
| Recepția a fost validată înainte de ieșire. | Tranzitul are stoc negativ. Validați ieșirea corespunzătoare și verificați stocul. Cereți contabilului să verifice contul de transfer. |
| La validarea ieșirii apare „Lipsește contul de debit…”. | Cereți contabilului să completeze **Contul de transfer al companiei românești**, în **Setări → Romania**. |
| La destinație lipsește marfă. | Validați cantitatea primită și creați restanța. Întocmiți nota de recepție și constatare de diferențe și anunțați contabilul. Diferența rămâne în tranzit până la clarificare. |
| La sfârșitul lunii există marfă în tranzit. | Trimiteți contabilului lista din raportul **Locații**. Nu generați închiderea de stoc fără acordul lui. |
| Marfa ajunge în alt depozit. | Verificați **Depozit** și **Traseul preferat** înainte de **Confirmă**. |
| Apare mesajul „Reaprovizionarea pentru acest produs și depozit a fost deja efectuată astăzi.” | Odoo oprește a doua cerere din aceeași zi. Modificați cantitatea pe transferurile create sau reveniți a doua zi. |
| Recepția din butonul **Creare transfer** nu are stoc disponibil. | Verificați dacă ieșirea este validată și dacă nu există o a doua recepție pe același tranzit. |
