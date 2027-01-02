# Declarația SAF-T (D406)

Declarația D406 trimite către ANAF datele din contabilitate într-un singur fișier XML: conturi, parteneri, facturi, plăți și taxe. Odoo construiește fișierul din înregistrările confirmate, iar dumneavoastră îl verificați înainte de depunere.

Articolul urmărește declarația de la calendarul fiscal până la depunere. Previzualizarea, validatorul și depunerea electronică apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Perioada este închisă: facturile sunt confirmate, extrasele sunt reconciliate, iar TVA este verificată în [decontul D300](decontul-de-tva-d300-generare-verificare-si-depunere.md).
- Compania are CUI, adresă, cont bancar și o persoană de contact cu nume, prenume și telefon.
- Dacă firma este înregistrată în scopuri de TVA, pe fișa ei din **Contacte** este bifat **TVA aplicabil**, iar codul fiscal începe cu RO.
- Partenerii au țara, județul și codul fiscal completate, iar produsele au referință internă și categorie.
- Contabilul a stabilit baza contabilă fiscală a companiei și periodicitatea declarației.

## 1. Verificați codurile SAF-T de pe taxe

Fiecare linie cu TVA ajunge în declarație cu un cod ANAF, preluat din taxa folosită pe factură. Din acest motiv, un cod lipsă pe taxă se repetă pe toate facturile care o folosesc.

- Deschideți **Contabilitate → Configurare → Taxe** și selectați taxa pe care o verificați.
- În pagina **Opțiuni Avansate**, verificați **Tipul fiscal SAF-T românesc** și **Cod fiscal SAF-T român** ①.

![Taxa de 21% pentru achiziții, cu tipul fiscal și codul SAF-T completate](images/sft_00_cod_taxa.png)

Taxele standard din România au codurile completate, deci verificați în special taxele pe care le-ați creat sau le-ați copiat.

## 2. Deschideți declarația din calendarul fiscal

- Deschideți **Contabilitate → Contabilitate → Declarații fiscale**.
- Găsiți cardul **D406 — SAF-T** al perioadei, verificați termenul afișat lângă nume și apăsați **Previzualizare D406** ①.

![Calendarul declarațiilor fiscale, filtrat pe decembrie, cu D406 și butonul Previzualizare D406](images/sft_01_declaratii.png)

Declarația se depune până în ultima zi a lunii următoare perioadei. Dacă ziua aceea nu este lucrătoare, termenul trece pe prima zi lucrătoare.

Cardul **D406 — SAF-T Active** este declarația anuală a mijloacelor fixe și se depune până la termenul situațiilor financiare.

:::{warning}
Dacă termenul legal cade chiar în ajunul unei sărbători legale, calendarul poate afișa o dată mai târzie. Respectați termenul legal: 31 decembrie 2026 pentru luna noiembrie 2026 și 31 mai 2027 pentru activele anului 2026.
:::

Periodicitatea se setează în **Contabilitate → Configurare → Tipurile de declarații**. Dacă rămâne necompletată, Odoo folosește periodicitatea decontului D300, iar pentru firmele neînregistrate în scopuri de TVA folosește trimestrul. Odoo recunoaște înregistrarea după prefixul RO al codului fiscal. Dacă perioada dumneavoastră de TVA este semestrul sau anul, D406 rămâne trimestrială, deci selectați trimestrul.

Dacă ați schimbat periodicitatea sau codul fiscal, apăsați ⋮ lângă titlul paginii și alegeți **Reîmprospătează**, pentru ca termenele să fie recalculate.

## 3. Generați previzualizarea

Puteți deschide același ecran și din **Contabilitate → Raportare → Previzualizare D406**, cu butonul **Nou(ă)**.

- Selectați **Tip declarație** ①: **Lunar / trimestrial**, **Active (anual)** sau **Stocuri (la cerere)**.
- Verificați perioada în **De la** ② și **Până la** ③.
- Apăsați **Generează** ④.

![Previzualizare D406 nouă, cu tipul declarației, perioada și butonul Generează](images/sft_02_previzualizare_noua.png)

Pentru o companie, un tip de declarație și o perioadă există o singură previzualizare. Dacă ați creat-o deja, deschideți-o pe cea existentă și apăsați **Regenerează**.

## 4. Corectați erorile și avertismentele

Problemele găsite apar în pagina **Avertismente**, pe trei niveluri. Dacă există cel puțin o eroare, previzualizarea trece în starea **Erori**, iar fișierul nu se generează.

- Rezolvați întâi liniile **Eroare** ①, de exemplu un produs fără referință internă.
- Apăsați **Corectează** ② pentru a deschide direct înregistrările cu problema.
- După corectare, reveniți în previzualizare și apăsați **Regenerează** ③.

![Pagina Avertismente, cu o eroare, butonul Corectează și butonul Regenerează](images/sft_03_avertismente.png)

Un **Avertisment** nu oprește generarea, dar poate arăta date care lipsesc din declarație. De exemplu, o tranzacție bancară nereconciliată nu ajunge în secțiunea plăților.

O **Informare** nu oprește nici ea generarea. Citiți-o totuși înainte de depunere, deoarece poate semnala date obligatorii ale firmei, cum sunt baza contabilă, contul bancar sau telefonul.

## 5. Verificați conținutul declarației

În starea **Generat**, paginile previzualizării arată exact datele din fișier, astfel încât le puteți compara cu rapoartele contabile.

- În pagina **Informații generale**, verificați că **Total debit** ① este egal cu **Total credit** ②.
- Comparați totalurile cu balanța de verificare a aceleiași perioade.
- Parcurgeți paginile **Plan de conturi**, **Clienți**, **Furnizori**, **Documente** și **TaxTable**.

![Declarația generată, cu totalurile egale și butoanele de descărcare și de depunere](images/sft_04_informatii_generale.png)

Pentru a găsi liniile care au ajuns în declarație fără cod de taxă:

- Apăsați butonul **Registru jurnal** din partea de sus și aplicați filtrul **Fără cod de taxă (000)** ①.

![Registrul jurnal filtrat pe liniile fără cod de taxă, cu coloanele de corecție](images/sft_05_fara_cod.png)

Codul 000 este normal pe liniile de TVA, de clienți, de furnizori și de bancă. Urmăriți liniile de venituri și de cheltuieli, unde codul ar trebui să existe. Verificați și conturile de impozite și contribuții, de exemplu 444, 446 și 4315.

Dacă taxa a fost omisă pe factură, corectați factura. Coloanele **Tip taxă SAF-T (corecție)** ② și **Cod taxă SAF-T (corecție)** se folosesc doar pentru linii care nu au nicio taxă și cu acordul contabilului.

## 6. Rulați validatorul

Validatorul caută problemele pe care ANAF le respinge frecvent și le afișează într-o singură listă.

- Deschideți **Contabilitate → Raportare → Validator SAF-T**.
- Completați tipul declarației și perioada ①, apoi apăsați **Validează** ② pentru a vedea lista problemelor.

![Validatorul SAF-T, cu o eroare și două avertismente pentru decembrie 2026](images/sft_06_validator.png)

Pentru a verifica și fișierul generat, descărcați-l cu **Descarcă XML**, apoi încărcați-l în **Fișier XML D406** ③ și validați din nou.

Verificarea din Odoo nu înlocuiește validarea cu aplicația ANAF, dar vă ajută să ajungeți acolo cu mai puține erori.

## 7. Depuneți declarația

- În previzualizare, apăsați **Creează depunere ANAF**. Odoo deschide depunerea, cu fișierul atașat.
- Apăsați **Validare DUK** ① pentru a verifica fișierul cu regulile ANAF, înainte de a-l semna.
- Verificați **Metodă depunere**. Pașii următori sunt pentru metoda **Manual (SPV / e-guvernare)**.
- Semnați fișierul și încărcați-l pe portalul ANAF, în afara Odoo.
- Completați **ID solicitare ANAF** cu indexul primit de la portal, apoi apăsați **Depune** ②.

![Depunerea D406 în starea Ciornă, cu butoanele Validare DUK și Depune](images/sft_07_depunere.png)

La depunerea manuală, butonul **Depune** nu trimite fișierul. El doar înregistrează că l-ați depus și trece declarația în starea **Depusă**.

- Când primiți recipisa, atașați-o în **Recipisă ANAF**, pentru ca dovada să rămână lângă declarație.

Găsiți toate depunerile în **Contabilitate → Raportare → Declarații ANAF → Depuneri electronice**. Starea **Depusă** nu înseamnă că declarația este corectă. Urmăriți recipisa până când ANAF confirmă că nu există erori, iar dacă apar erori, corectați-le și retrimiteți declarația completă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați modificat o factură după generare. | Apăsați **Regenerează**, deoarece previzualizarea păstrează datele de la ultima generare. |
| ANAF a acceptat declarația, dar datele erau greșite. | Corectați înregistrările, apăsați **Regenerează**, apoi **Creează depunere ANAF**. Odoo marchează depunerea nouă ca **Rectificativă**. Ea conține toată declarația, nu doar corecțiile. |
| Validatorul avertizează că lipsește nota de închidere a TVA. | Înregistrați închiderea TVA a perioadei, apoi regenerați declarația. |
| ANAF cere declarația de stocuri. | Creați câte o previzualizare cu tipul **Stocuri (la cerere)** pentru fiecare lună sau trimestru din solicitare și respectați termenul indicat de ANAF. |
| Un partener persoană fizică nu are cod fiscal. | Întrebați contabilul ce identificare se raportează. Nu introduceți un cod inventat. |
| Funcția de previzualizare nu este instalată. | Deschideți **Cartea mare**, apăsați ⋮ lângă titlu și selectați **SAF-T (Declarația D406)**. |

## Articole conexe

- [Decontul de TVA D300](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Jurnale de TVA](jurnale-de-tva-vanzari-si-cumparari.md)
- [Mijloace fixe](mijloace-fixe.md)

**Proces:** CB016
