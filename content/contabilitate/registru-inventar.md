# Registrul-inventar anual

Registrul-inventar (formularul 14-1-2) este registrul contabil în care adunați, la sfârșitul exercițiului, elementele de activ, datorii și capitaluri, cu valoarea din contabilitate și cu valoarea stabilită la inventariere. El nu înlocuiește listele de inventariere. Listele arată ce a numărat comisia, iar registrul recapitulează rezultatul pe categorii. Registrul se întocmește și la începutul, și la încetarea activității.

Odoo construiește recapitulația din soldurile contabile confirmate la data raportului. Comisia completează apoi valorile de inventar și cauzele diferențelor. Registrul nu creează nicio notă contabilă. Ecranele apar numai dacă funcția este instalată în baza dumneavoastră.

În exemplu, Compania Demo SRL închide anul 2026 cu o autoutilitară, marfă, clienți, bani în bancă, capital de 200.000 lei și un profit net de 22.113 lei.

## Înainte de a începe

- Toate documentele anului sunt confirmate. Ciornele nu intră în calcul.
- Ați înregistrat amortizarea, ajustările și diferențele constatate la inventariere. În exemplu, ajustarea de 1.000 lei pentru marfa deteriorată este deja înregistrată.
- Ați [închis veniturile și cheltuielile prin contul 121](inchiderea-veniturilor-si-cheltuielilor-prin-contul-121.md). Altfel, rezultatul anului lipsește din capitaluri.
- Pentru crearea și confirmarea registrului aveți drepturi de contabil șef.

## 1. Creați registrul

- Deschideți **Contabilitate → Raportare → Registrul Inventar** și apăsați **Nou(ă)**.
- Verificați **An fiscal** ① și **Data raportului** ②. În ianuarie, Odoo propune anul nou, deci treceți 2026 și 31 decembrie 2026.
- Completați semnatarii din grupul **Semnături** și salvați.
- Apăsați **Generează linii** ③.

![Registrul nou, cu anul, data raportului și butonul Generează linii](images/rin_1.png)

Pentru o companie și un an există un singur registru în Odoo. Dacă vă trebuie încă unul în același an, de exemplu la încetarea activității, întocmiți-l separat.

## 2. Verificați valorile și completați diferențele

Registrul are 12 categorii, de la imobilizări la alte pasive. Imobilizările apar la valoarea rămasă, după scăderea amortizării, iar stocurile după scăderea ajustărilor. Comparați **Valoare contabilă** ① cu balanța de verificare.

Dacă comisia a stabilit altă valoare, modificați **Valoare de inventar** ② și scrieți explicația în **Cauze diferențe** ③. Odoo calculează diferența în plus sau în minus.

Dacă diferența este deja în contabilitate, cele două valori coincid și nu o mai treceți. Dacă nu este, înregistrați nota contabilă, apoi generați din nou liniile. Când valoarea de inventar a unui bun este mai mare decât cea contabilă, păstrați valoarea contabilă.

![Liniile registrului, cu valoarea contabilă, valoarea de inventar și cauzele diferențelor](images/rin_2.png)

În exemplu, activele însumează 268.500 lei (imobilizări 50.000, stocuri 29.000, creanțe 33.600, bani 155.900). Capitalurile de 222.113 lei și datoriile de 46.387 lei dau tot 268.500 lei. Rândul de total din Odoo (537.000 lei) adună activele cu pasivele, deci nu îl folosiți ca total al bilanțului.

:::{warning}
Dacă aveți pierdere, profit repartizat (129), împrumuturi (16x) sau ajustări pentru creanțe (49x), comparați liniile cu balanța și corectați-le manual. Odoo nu tratează corect aceste conturi în registru.
:::

Valorile din coloana **Recapitulație** apar în limba engleză, pe ecran, în PDF și în fișierul Excel. În pagina **Linii registru**, coloana **Categorie** are denumirile în română. În paginile de detaliere, și categoriile sunt în engleză.

## 3. Detaliați mijloacele fixe

- Apăsați **Detaliază mijloace fixe** ①.
- În pagina **Mijloace fixe (detaliere)**, verificați pentru fiecare bun valoarea de intrare, amortizarea cumulată la data raportului și valoarea rămasă ②.

![Detalierea autoutilitarei, cu valoarea de intrare, amortizarea și valoarea contabilă](images/rin_3.png)

Lista vine din [mijloacele fixe](mijloace-fixe.md). O diferență față de soldul conturilor arată de obicei un bun care lipsește din evidența activelor.

## 4. Generați anexele analitice

- Apăsați **Generează anexe analitice** ①. Creanțele și datoriile sunt detaliate și pe **Partener** ②, ceea ce ajută la [confirmarea soldurilor](confirmarea-soldurilor-cu-partenerii-extras-de-cont.md).

![Anexele analitice, pe cont și pe partener](images/rin_4.png)

:::{important}
Anexele arată soldurile brute. Conturile de amortizare și de ajustări (de exemplu 2813 și 397) nu apar, deci autoutilitara figurează cu 60.000 lei, iar marfa cu 30.000 lei. Totalul anexelor nu coincide cu registrul.
:::

## 5. Confirmați și tipăriți

- Apăsați **Confirmă**. Starea devine **Confirmat** ① și registrul nu mai poate fi modificat.
- Apăsați **Tipărește PDF** ② pentru formularul de semnat sau **Export XLSX** ③ pentru Excel. Fișierul Excel are și o foaie cu mijloacele fixe.
- Pentru o corectură, un contabil șef apasă **Resetează la ciornă** ④.

![Registrul confirmat, cu butoanele de tipărire, export și resetare](images/rin_5.png)

Păstrați registrul semnat împreună cu listele de inventariere și cu procesul-verbal al comisiei, timp de 5 ani de la 1 iulie a anului următor.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați mai confirmat documente după generare. | **Recalculează valori** actualizează doar valoarea contabilă. Valoarea de inventar rămâne cea veche, deci apar diferențe false. Verificați fiecare linie sau apăsați **Generează linii**. |
| Apăsați din nou **Generează linii**. | Liniile automate se refac, iar valorile de inventar și cauzele completate pe ele se pierd. Liniile adăugate manual rămân. |
| Aveți obiecte de inventar în folosință. | Dacă funcția este instalată, folosiți **Anexa în afara bilanțului (8035)**. Anexa nu intră în totaluri. |
| Aveți liste de inventariere în Odoo. | Butonul **Preia din liste inventariere** completează valoarea de inventar a stocurilor din listele validate. |
| Odoo spune că anul există deja. | Deschideți registrul existent. |

## Articole conexe

- [Situațiile financiare anuale](situatii-financiare.md)
- [Închiderea de lună: lista de verificare](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md)
- [Rapoarte și solduri](rapoarte-si-solduri.md)
