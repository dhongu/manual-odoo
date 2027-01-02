# Obiecte de Inventar (303/603/8035)

Obiectele de inventar sunt bunuri folosite în activitatea firmei, cu valoarea sub pragul pentru mijloace fixe. Costul lor devine cheltuială la darea în folosință, fără amortizare (OMFP 1802/2014).

Din anul fiscal 2026, pragul fiscal este de 5.000 lei (Codul fiscal, art. 28 alin. (2) lit. b)). Până în 2025 a fost de 2.500 lei. Contabilul aplică pragul din politica contabilă a firmei. Bunurile înregistrate deja ca mijloace fixe nu se mută automat la obiecte de inventar.

Odoo urmărește fiecare obiect de la recepție până la scoaterea din gestiune. Contul 8035 ține evidența în afara bilanțului și nu schimbă rezultatul firmei.

Ecranele apar numai dacă funcția este instalată în baza dumneavoastră.

## Înainte de a începe

- Aveți dreptul de gestionar sau de manager pentru obiecte de inventar și drepturi de stoc.
- Firma folosește contabilitatea de stoc românească.
- Pe companie, opțiunea **Utilizare cont 8035 (extracontabil)** este selectată. Contabilul verifică conturile și jurnalul.
- Produsul este de tip **Bunuri**, cu opțiunea **Urmărește stocul**.
- Pe produs, selectați **Obiect de Inventar (RO)**.
- În **Cont 8035**, selectați contul 803500. Dacă lăsați câmpul gol, Odoo caută contul 8035.

![Fișa produsului cu urmărirea stocului, categoria, bifa Obiect de Inventar și contul 8035](images/obi_01_produs.png)

Categoria produsului are:

- **Evaluare stocuri**: **Perpetuă (la facturare)**;
- **Cont stoc**: 303000;
- **Cont de cheltuieli** și **Variație stoc**: 603000.

![Categoria obiectelor de inventar cu evaluarea perpetuă și conturile 303 și 603](images/obi_02_categorie.png)

:::{warning}
Cu contabilitatea de stoc românească, Odoo ia conturile notei de dare în folosință de pe categorie. Nota corectă este 603 = 303. Cu o categorie de mărfuri, nota poate fi 607 = 371. Dacă pe categorie lipsesc conturile, Odoo folosește conturile implicite ale firmei.
:::

## 1. Verificați obiectul în registru

Cumpărați obiectul prin comandă de achiziție, validați recepția și înregistrați factura. Odoo creează singur fișa la validarea recepției.

În exemplu, factura de 900 lei plus TVA 21% înregistrează Dr 303000 900 lei și Dr 442600 189 lei, Cr 401100 1.089 lei.

- Deschideți **Inventar → Obiecte de Inventar → Registru OI**.
- Ștergeți filtrul **Dat în Folosință**, ca să vedeți toate fișele.
- Verificați că fișa are starea **Recepționat (în stoc 303)**.

![Registrul obiectelor de inventar cu butonul Nou(ă) și starea fișei](images/obi_03_registru.png)

Pentru un obiect intrat altfel, apăsați **Nou(ă)** și completați:

| Câmp | Ce completați |
|---|---|
| **Denumire** | Numele obiectului. Obligatoriu. |
| **Nr. Inventar** | Odoo îl completează, de exemplu OI/2026/0001. |
| **Produs** | Un produs marcat ca obiect de inventar. |
| **Cantitate** și **Valoare Unitară (RON)** | Odoo calculează **Valoare Totală**. |
| **Responsabil** | Persoana care răspunde de bun. |
| **Locație / Departament** | Text liber; nu este o locație de stoc. |
| **Data Intrare Gestiune** | Data intrării. Obligatoriu. |

Obiectul trebuie să existe și în stocul depozitului, altfel darea în folosință este refuzată.

La darea în folosință, Odoo înlocuiește valoarea fișei cu costul din stoc, dacă diferă.

## 2. Dați obiectul în folosință

- Deschideți fișa și apăsați **Dă în Folosință**.

![Fișa recepționată cu butonul Dă în Folosință](images/obi_04_fisa.png)

- Selectați **Salariat**, dacă apare câmpul.
- Completați **Locație / Departament** și verificați **Responsabil**.
- Verificați **Data Dare în Folosință**.
- Apăsați **Confirmă și Tipărește Bon**.

![Fereastra Dare în Folosință cu salariatul, locația, data și butonul de confirmare](images/obi_05_dare.png)

Pentru mai multe obiecte, folosiți **Obiecte de Inventar → Dare în Folosință (batch)**. Fiecare fișă se dă în folosință cu toată cantitatea ei.

Starea devine **Dat în Folosință**. În **Documente Contabile** găsiți nota 603=303, înregistrarea 8035 și bonul.

![Fișa dată în folosință cu documentele contabile și butonul Scoate din Gestiune](images/obi_06_in_folosinta.png)

## 3. Verificați notele contabile

- Deschideți **Notă 603=303** și **Înregistrare 8035 (intrare)**.

![Nota 603=303 cu debit 603000 și credit 303000](images/obi_07_nota.png)

Pentru obiectul de 900 lei, cu data dării în folosință:

| Operațiune | Debit | Credit | Suma |
|---|---|---|---|
| Dare în folosință | 603000 | 303000 | 900 lei |
| Evidență extrabilanțieră | 803500 | 803999 | 900 lei |

Contul 803999 este o contrapartidă tehnică, necesară numai pentru ca nota să se închidă în Odoo. Apare în balanță, dar nu schimbă bilanțul sau rezultatul firmei.

## Pașii următori

Scoaterea din gestiune, documentele tipăribile și reconcilierea contului 8035 sunt în articolul [Obiecte de inventar: scoatere din gestiune și reconciliere](obiecte-de-inventar-scoatere-si-reconciliere.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Darea în folosință este refuzată din lipsă de stoc. | Verificați recepția și depozitul fișei. |
| Doriți darea în folosință numai după factură. | Pe companie, selectați **Cere factura înainte de darea în folosință**. |
| Factura vine după darea în folosință, la alt preț. | Fișa și notele nu se modifică. Trimiteți contabilului diferența, pentru regularizarea conturilor și a fișei. Ca să evitați situația, selectați pe companie **Cere factura înainte de darea în folosință**. |

**Proces:** ST013
