# Obiecte de inventar: scoatere din gestiune și reconciliere

Acest articol continuă articolul [Obiecte de Inventar (303/603/8035)](obiecte-de-inventar-303-603-8035.md). Arată cum scoateți un obiect dat în folosință și cum verificați contul 8035.

## Înainte de a începe

- Obiectul are fișa în starea **Dat în Folosință**.
- Aveți drepturile descrise în primul articol.

## 4. Scoateți obiectul din gestiune

- Pe fișa dată în folosință, apăsați **Scoate din Gestiune**.
- Completați **Data Scoatere**, **Tip Scoatere** și **Motiv**.
- Selectați **Comisie Inventariere**. Odoo nu o cere obligatoriu, dar procesul-verbal de casare trebuie completat de comisie.
- Apăsați **Confirmă și Tipărește PV**.

![Fereastra de scoatere din gestiune cu data, tipul, motivul și comisia](images/obi_08_scoatere.png)

Urmarea depinde de **Tip Scoatere**:

| Tip | Stare după confirmare | Note, pentru obiectul din exemplu |
|---|---|---|
| **Restituit în magazie** | **Recepționat (în stoc 303)**; obiectul revine în stoc. | 603000 și 303000 cu −900 lei (storno în roșu); 803999 = 803500, 900 lei. |
| **Casată** | **Scos din Gestiune**. | Numai 803999 = 803500, 900 lei. |
| **Pierdută / Lipsă**, neimputată | **Scos din Gestiune**. | Numai ieșirea din 8035. |
| **Pierdută / Lipsă**, cu **Imputat** | **Scos din Gestiune**. | Ieșirea din 8035 și creanța, fără TVA: 428200 = 758800 pentru salariat; contul 461 = 758800 pentru terț. |

În tabel, primul cont este cel debitat. La casare nu apare o cheltuială nouă: costul a fost înregistrat pe 603000 la darea în folosință. Dacă rezultă materiale care se pot folosi sau vinde, anunțați contabilul; Odoo nu le înregistrează.

Fișa scoasă din gestiune păstrează tipul scoaterii, comisia, motivul și notele.

![Fișa unui obiect casat cu starea Scos din Gestiune, tipul scoaterii și documentele contabile](images/obi_10_fisa_scoasa.png)

**Restituirea** în același an anulează cheltuiala, la valoarea fișei. Fără contabilitatea de stoc românească, nota este 303000 = 603000, în negru. Obiectul poate fi dat din nou în folosință.

Pentru o lipsă imputată, selectați **Imputat**, alegeți salariat sau terț și completați **Persoana căreia i se impută**. Completați **Sumă imputată** cu valoarea de înlocuire stabilită de comisie. Dacă o lăsați goală, Odoo folosește valoarea fișei, care poate fi prea mică. În exemplu, lipsa de 1.200 lei generează o creanță față de salariat.

Dacă firma a stabilit altă sumă în documentul de imputare, completați-o. Nota din Odoo nu înlocuiește documentele. Nu rețineți suma din salariu fără confirmarea responsabilului de personal.

:::{warning}
La obiectele de inventar, Odoo nu ajustează TVA-ul dedus la cumpărare. Contabilul decide, înainte de decontul lunii:

- **Lipsă imputată:** suma imputată nu poartă TVA. Ajustarea TVA-ului dedus la cumpărare poate fi totuși necesară.
- **Lipsă neimputată:** TVA-ul dedus se ajustează de regulă, dacă firma nu dovedește distrugerea, pierderea sau furtul (Codul fiscal, art. 304). Cheltuiala poate fi nedeductibilă la impozitul pe profit.
- **Casare:** păstrați procesul-verbal și dovada distrugerii. Fără dovezi, organul fiscal poate cere ajustarea TVA-ului.
:::

Pentru obiectele deja date în folosință, cereți confirmarea consultantului contabil sau fiscal.

## Documente tipăribile

În registru, selectați fișele, apăsați **Tipăriți** și alegeți documentul:

- **Bon de Dare în Folosință**;
- **PV Scoatere din Gestiune**;
- **Registru OI**.

![Meniul Tipăriți din registru cu bonul, procesul-verbal și registrul](images/obi_11_tiparire.png)

## 5. Reconciliați contul 8035

- În registru, selectați o fișă.
- Apăsați **Verifică reconciliere 8035**.

Odoo compară soldul contului 8035 cu valoarea tuturor obiectelor date în folosință. Dacă diferă, afișează o avertizare cu diferența.

![Mesajul de reconciliere 8035 cu sold egal cu valoarea obiectelor în folosință](images/obi_09_reconciliere.png)

Faceți verificarea periodic, de exemplu la inventarierea anuală. O diferență poate apărea dacă cineva modifică sau șterge manual note 8035 sau dacă valoarea fișei se schimbă după darea în folosință. Verificarea nu înlocuiește inventarierea fizică.

## Casarea obiectelor vechi

- Deschideți **Obiecte de Inventar → Casare obiecte de inventar vechi**.
- Verificați **În folosință de peste (luni)**; implicit sunt 12.
- Completați **Constatările comisiei** și **Comisie Inventariere**.
- Scoateți din listă obiectele încă folosite, apoi apăsați **Casează și tipărește PV**.

![Fereastra de casare a obiectelor vechi cu numărul de luni, constatările și comisia](images/obi_12_casare_vechi.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Scoateți mai multe obiecte odată. | Folosiți **Obiecte de Inventar → Scoatere din Gestiune (batch)**. |
| Restituiți în alt an un obiect dat în folosință. | Întrebați contabilul înainte de confirmare. Odoo folosește tot contul 603, deci micșorează cheltuielile anului curent. |

**Proces:** ST013
