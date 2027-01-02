# Corelarea declarațiilor fiscale

Aceeași factură ajunge în mai multe declarații: în decontul de TVA, în D394, în SAF-T și, prin SPV, în e-Factura. ANAF le poate compara între ele, deci este mai bine să găsiți nepotrivirile înainte de depunere. Raportul **Audit corelare declarații** adună într-un singur ecran câteva dintre aceste verificări, pentru perioada aleasă.

Rulați-l după ce ați confirmat documentele lunii și înainte de a închide TVA. Raportul nu corectează nimic și nu creează note contabile. El arată documentele de verificat, iar corecția o faceți în document.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Ce verifică raportul

| Secțiunea | Ce compară | De unde ia datele |
|---|---|---|
| **TVA: D300 ↔ Jurnale TVA (D394)** | Totalul TVA colectate și al TVA deductibile din decont cu totalurile jurnalelor de TVA. | D300 și jurnalele de vânzări și de cumpărări. |
| **SAF-T (D406) — pre-validare** | Datele firmei, codul fiscal și țara partenerilor, tipul conturilor, codurile SAF-T ale taxelor. | Notele confirmate ale perioadei, partenerii și taxele lor. |
| **e-Factura recepționată — duplicate** | Facturile de furnizor cu același cod fiscal, număr, dată și total. | Facturile din Odoo cu data facturii în perioadă, inclusiv ciornele. Cele anulate nu se iau în calcul. |

Numai prima secțiune compară sume între declarații. Nu verifică D390 și nu citește fișierul D394: compară D300 cu jurnalele de TVA. De asemenea, **nu** compară totalurile din SAF-T cu D300, nu caută facturi din SPV neînregistrate și nu verifică facturile emise. Pentru facturile lipsă folosiți [Reconcilierea cu decontul precompletat e-TVA](etva.md) și lista [Mesaje SPV](mesaje-spv.md).

Dacă funcția din care se iau datele nu este instalată, secțiunea arată **Verificare indisponibilă (modul neinstalat).** Fără D300 sau fără jurnalele de TVA lipsește prima comparație, fără validatorul SAF-T lipsește a doua, iar fără deduplicarea e-Factura lipsește a treia.

:::{important}
Secțiunea TVA poate arăta **Verificare indisponibilă** și atunci când D300 și jurnalele de TVA sunt instalate. Mesajul înseamnă că sumele **nu au fost comparate**, nu că ele coincid. Faceți comparația după pasul 5.
:::

## Înainte de a începe

- Facturile și notele lunii sunt confirmate.
- Compania are cod fiscal, adresă completă, telefon, cont bancar și o persoană de contact cu nume, prenume și telefon.
- Baza contabilă fiscală SAF-T a companiei este completată. Vedeți [Declarația SAF-T](saft.md).

## 1. Rulați raportul

- Deschideți **Contabilitate → Raportare → Audit corelare declarații**, din grupul **Rapoarte de extras**.
- Apăsați butonul cu data ① și selectați perioada. Raportul se deschide pe luna curentă, deci alegeți luna pe care o declarați.
- Citiți numărul de lângă simbolul ⚠ din titlul fiecărei secțiuni. El arată câte rânduri aveți de verificat.

![Auditul pe decembrie 2026, cu un partener fără cod fiscal și două facturi posibil duplicate](images/adc_01_raport.png)

În exemplu, raportul pe decembrie 2026 semnalează două probleme:

- **Client Demo SRL** nu are cod fiscal ②. Odoo îl tratează ca persoană fizică tocmai pentru că îi lipsește codul.
- Două facturi de furnizor, de câte 2.420 lei, par a fi același document ③.

Coloanele **Așteptat** și **Diferență** sunt goale la aceste constatări, deoarece nu compară două sume. La duplicate, **Găsit** arată totalul facturii.

## 2. Deschideți factura semnalată

- Lângă **Posibil duplicat**, apăsați ⋮ și alegeți **Vizualizează nota contabilă** ①.

![Meniul constatării, cu opțiunea Vizualizează nota contabilă](images/adc_02_meniu.png)

- Citiți avertismentul de duplicat ①.
- Comparați **Referință factură** ②, furnizorul, data și totalul cu documentul primit.

![Factura înregistrată a doua oară, cu avertismentul și referința BET-1215](images/adc_03_factura.png)

Aceeași factură apare de două ori, de regulă, când a fost introdusă manual și apoi creată din SPV. Dacă în SPV există un singur document, una dintre înregistrări este în plus.

## 3. Anulați duplicatul

Păstrați factura legată de mesajul din SPV, de recepție sau de plată și anulați-o pe cealaltă.

- Pe factura în plus, apăsați **Resetare la Ciornă** ③.
- Apăsați **Anulează**.

Duplicatul nu dublează doar datoria către furnizor. În exemplu, rd. 30 din D300 arăta 840 lei TVA deductibilă, iar după anulare arată 420 lei. Jurnalul de cumpărări conținea aceeași eroare, deci o comparație între D300 și jurnale nu ar fi găsit-o.

### Dacă perioada este deja declarată

Nu anulați factura. Stornați dublura în perioada curentă printr-o notă de credit internă, cu taxa **21% REG D** sau **11% REG D**, ca TVA să scadă la rd. 33. Pentru o dublură de 2.000 lei, nota de credit pune la rd. 33 baza -2.000 lei și TVA -420 lei.

Dacă dublura a intrat în D394 sau în SAF-T, stabiliți cu contabilul redepunerea lor pentru perioada inițială. Dacă factura este din alt an, stabiliți și contul de corecție (1174).

## 4. Completați datele partenerului

- Deschideți **Contabilitate → Clienți → Clienți** și clientul semnalat.
- Completați **TVA** ① cu codul fiscal din documentele lui și salvați.

![Fișa clientului, cu codul fiscal completat](images/adc_04_cod_fiscal.png)

Dacă partenerul are CUI, dar nu este plătitor de TVA, lăsați **TVA** necompletat. Apăsați **+** de lângă acest câmp, alegeți **ID Companie** și scrieți CUI-ul fără RO. Raportul acceptă și acest cod.

Nu introduceți un cod inventat pentru ca rândul să dispară. Pentru o persoană fizică reală, constatarea poate rămâne în raport. Verificați în [Declarația SAF-T](saft.md) cum se tratează partenerii fără cod fiscal.

## 5. Comparați D300 cu jurnalele de TVA

Faceți această comparație dacă prima secțiune arată **Verificare indisponibilă**.

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 300** pe aceeași perioadă.
- Notați TVA de la rd. 19 ① și de la rd. 30 ②.

![Decontul pe decembrie 2026, cu totalul TVA colectate și al TVA deductibile](images/adc_05_d300.png)

- Deschideți jurnalele de vânzări și de cumpărări și comparați totalurile.

| D300 | Jurnalele de TVA | În exemplu |
|---|---|---|
| Rd. 19, TVA colectată | Jurnal de vânzări, **TVA**, plus jurnal de cumpărări, **TVA colectată (taxare inversă)** | 17.123,40 lei + 0 lei |
| Rd. 30, TVA deductibilă | Jurnal de cumpărări, **TVA deductibilă totală** | 420 lei |

Rd. 30 nu cuprinde rd. 33, dar coloana **TVA deductibilă totală** include și facturile cu **REG D**. Dacă aveți astfel de facturi, comparați coloana cu suma rândurilor 30 și 33. Diferența față de rd. 30 este atunci justificată.

Nu uitați a doua coloană de la rd. 19. Dacă aveți achiziții cu taxare inversă și comparați numai jurnalul de vânzări, obțineți o diferență care nu este o eroare. Comparația pe fiecare rând este descrisă în [Jurnale de TVA](jurnale-de-tva-vanzari-si-cumparari.md#5-comparați-recapitulația-cu-d300).

O diferență de cel mult 1 leu vine din rotunjire. Pentru una mai mare, căutați un document cu sumă în **TVA fără grile D300**: taxa lui nu duce la niciun rând din decont.

## 6. Rulați din nou raportul

- Deschideți din nou auditul, pe aceeași perioadă.
- Verificați că secțiunile corectate arată **✓ Concordant — nicio neconcordanță.**
- Apăsați **Tipăriți** ① și păstrați PDF-ul la dosarul lunii. Pentru Excel, apăsați rotița de lângă titlu, apoi **XLSX**.

![Auditul după corecții: SAF-T și e-Factura sunt concordante](images/adc_06_raport_curat.png)

PDF-ul arată starea din momentul tipăririi. Dacă prima secțiune rămâne **Verificare indisponibilă**, păstrați lângă el și comparația făcută la pasul 5.

:::{important}
Un raport fără constatări nu înseamnă că declarația SAF-T va fi acceptată. Auditul rulează numai o parte dintre verificări. De exemplu, nu caută partenerii fără județ, produsele fără categorie și nota de închidere a TVA care lipsește. Rulați și **Contabilitate → Raportare → Validator SAF-T**, apoi validați fișierul după pașii din [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md).
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ambele facturi semnalate sunt reale. | Comparați numerele din documentele originale. Dacă diferă, corectați **Referință factură**. Dacă toate datele coincid, cereți furnizorului o confirmare înainte de a păstra două înregistrări. |
| Duplicatul nu apare în raport. | Cele două facturi diferă prin număr, dată sau total. Căutați în lista de facturi după furnizor și sumă. |
| Lipsesc date ale companiei. | Completați-le în setările companiei. Fără cont bancar, telefon sau persoană de contact, fișierul SAF-T nu se poate genera corect. |
| O taxă nu are cod SAF-T. | Completați codul pe taxă, după pasul 1 din [Declarația SAF-T](saft.md). |
| Textul unei constatări este tăiat pe ecran. | Citiți mesajul întreg în **Validator SAF-T**, rulat pe aceeași perioadă. |
| Declarați trimestrial. | Alegeți trimestrul din butonul cu data. |

## Articole conexe

- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Declarația 394](declaratia-394-d394-generare-verificare-si-depunere.md)
- [Reconcilierea cu decontul precompletat e-TVA](etva.md)
- [Închiderea de lună: checklist](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md)
