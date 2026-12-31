# Declarația 394 (D394) – generare, verificare și depunere

Declarația 394 arată, pe parteneri și documente, livrările și achizițiile făcute în România. Odoo o completează din facturile confirmate, pe baza taxelor. Nu introduceți date manual și nu apar note contabile.

Se depune de firmele înregistrate în scopuri de TVA, pe aceeași perioadă ca D300, chiar dacă nu au avut operațiuni. Termenul este 30 inclusiv a lunii următoare. Pentru luna ianuarie, termenul este 28 sau 29 februarie.

## Înainte de a începe

- Verificați [jurnalele de TVA](jurnale-de-tva-vanzari-si-cumparari.md) și [decontul D300](decontul-de-tva-d300-generare-verificare-si-depunere.md).
- Pe companie completați CUI-ul, adresa completă și județul.
- Ecranele apar numai dacă funcția D394 este instalată.

## 1. Deschideți declarația

- Deschideți **Contabilitate → Raportare**, grupul **Declarații ANAF**.
- Apăsați **Declarație 394** ①. Se deschide jurnalul de TVA de vânzări.

![Meniul Raportare cu opțiunea Declarație 394](images/d394_01_meniu.png)

## 2. Completați datele firmei

- Deschideți **Setări → Contabilitate → Declarații ANAF România**.
- Completați **Cod CAEN** ① și **Întocmit de** ②.

![Setările declarațiilor ANAF: cod CAEN și persoana care întocmește](images/d394_02_setari.png)

Contactul din **Întocmit de** are nevoie de funcție și de CNP. Fără CNP, declarația arată CUI-ul firmei în locul lui, iar Odoo afișează un avertisment. Dacă declarația este întocmită de o firmă, alegeți firma și completați CUI-ul ei. Completați și **Reprezentant legal**, cu administratorul firmei dumneavoastră. Altfel, firma de contabilitate apare și ca reprezentant legal.

## 3. Setați opțiunile declarației

- Selectați **Perioadă D394** ①.
- Bifați **D394 TVA la încasare** ② numai dacă firma aplică acest sistem.
- Bifați **D394 Persoane afiliate** dacă ați avut operațiuni cu persoane afiliate.
- Stabiliți cu contabilul bifa **Opțiune D394**. Ea este acordul ca partenerii să vadă la ANAF tranzacțiile comune, valabil tot anul.

![Opțiunile declarației 394 din setări](images/d394_03_optiuni.png)

## 4. Verificați partenerii

- La firme, verificați **TVA** ① și bifa **Plătitor TVA (scpTVA)** ②.
- La persoane fizice și firme fără cod de TVA, completați județul ③.

![Fișa partenerului cu codul de TVA, bifa de plătitor și județul](images/d394_04_partener.png)

Statutul partenerului se citește la data documentului. Pagina **Monitorizare ANAF** permite sincronizarea cu ANAF, care trimite o interogare către ANAF.

## 5. Stabiliți tipul documentului

- Pe factura sau bonul în ciornă, verificați **Tip document D394** ①.

![Factură de furnizor în ciornă cu câmpul Tip document D394](images/d394_05_tip_document.png)

Valoarea se propune din jurnal. După confirmare nu o mai schimbați. Facturile simplificate și bonurile primite se adună în sinteza declarației, nu pe parteneri.

La taxare inversă, completați **Cod produs D394** pe produs sau pe categorie. Codurile sunt în **Contabilitate → Configurare → Contabilitate → Coduri produs D394**.

## 6. Verificați operațiunile

- Verificați jurnalul de vânzări și jurnalul de cumpărări ale perioadei.

| Tip | Operațiunea | În exemplu (noiembrie 2026) |
|---|---|---|
| **L** | livrare cu TVA | 9.500 lei la 21%, 2.000 lei la 11% |
| **A** | achiziție în regim normal | 4.000 lei la 21%, 1.000 lei la 11% |
| **V** | livrare cu taxare inversă | 3.000 lei |
| **C** | achiziție cu taxare inversă | 2.000 lei, TVA 420 lei |
| **N** | achiziție de la un neplătitor | 600 lei |
| **AÎ** | achiziție de la un furnizor cu TVA la încasare | nu apare în exemplu |

Sumele L, V, A, C și N se regăsesc în D300 la rândurile 9, 10, 13, 24, 25, 12.1 / 26.1 și 29. Cele 9.500 lei la 21% includ o factură storno de −1.000 lei și o vânzare de 500 lei către o persoană fizică.

D394 nu se compară sumă cu sumă cu D300. Nu intră operațiunile din D390, importul, exportul și operațiunile scutite de TVA. Intră livrările cu TVA românească către parteneri străini și serviciile cu taxare inversă primite din afara UE.

## 7. Generați fișierul

- Apăsați **D394 file XML (Soft J)** ① sau **D394 file XDP (Soft A)** ②.

![Butoanele de export D394 din jurnalul de TVA](images/d394_06_export.png)

Fișierul cuprinde și vânzările, și cumpărările perioadei. Filtrul pe partener nu se aplică la export. Dacă Odoo găsește o eroare, oprește exportul și numește documentele sau partenerii.

- Validați XML-ul în DUKIntegrator. Corectați erorile în Odoo, nu în fișier.
- Semnați și depuneți declarația în portalul ANAF.
- Păstrați fișierul depus, recipisa și jurnalele.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul despre codul CAEN. | Completați un cod real de 4 cifre. |
| Partener român fără CUI și fără județ. | Completați județul sau sectorul. |
| Operațiune V sau C fără cod de produs. | Completați **Cod produs D394**. |
| Serii de facturi alocate prin decizie internă. | Pe jurnal, pagina **Configurari Avansate**, completați grupul **D394 – Plaje de facturi**. |
| Facturi emise de terți în numele firmei. | La **Tip facturi D394** alegeți varianta și completați terțul. |
| Trimestrial. | În raport selectați tot trimestrul. |
| Agenții de turism, bunuri second-hand, încasări fără factură. | Nu se completează automat. Adăugați-le cu contabilul. |
| Bon fiscal primit, cu TVA dedusă. | Bonul trebuie să aibă codul de TVA al firmei și cel mult 100 de euro, cu TVA inclusă. Peste această sumă cereți factură. Fără factură, TVA nu se deduce, iar Odoo oprește exportul. |
| Factură cu TVA la încasare. | Se declară o singură dată, în perioada emiterii sau a primirii, chiar dacă nu este plătită. |
| Factură primită în altă perioadă decât cea a emiterii. | Se declară în perioada primirii, fără redepunere. |
| Ați găsit o eroare după depunere. | Depuneți o nouă declarație completă, care o înlocuiește pe prima. |

**Procese:** CB015, CB046
