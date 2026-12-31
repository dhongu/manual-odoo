# Cheltuieli și venituri înregistrate în avans (4711/4721)

O cheltuială plătită acum pentru lunile următoare se repartizează pe acele luni, prin contul 471 (în Odoo, 4711). Exemple: chirii, abonamente, asigurări. La venituri se folosește contul 472 (în Odoo, 4721).

Odoo face repartizarea singur, după perioada de pe linia documentului.

## Înainte de a începe

- În **Contabilitate → Configurare → Setări** sunt completate conturile 4711 și 4721 și un jurnal de operațiuni diverse. Le completează funcția pentru România, la instalare.
- Stabiliți dacă notele se generează la validarea documentului sau manual. Exemplele folosesc validarea.

## 1. Creați factura furnizorului

- Deschideți **Contabilitate → Furnizori → Facturi** și apăsați **Nou(ă)**.
- Completați furnizorul, **Data facturii** și linia.
- În **Cont**, lăsați contul real de cheltuieli, de exemplu 628 sau 613. Nu puneți 4711.
- Deschideți lista de coloane din capătul tabelului și bifați **Dată amânată**.

![Lista de coloane, cu Dată amânată bifată](images/cva_01_coloana_data_amanata.png)

- Sub cont, completați prima și ultima zi a perioadei.
- Apăsați **Confirmă**.

Perioada se calculează pe luni calendaristice: începe în prima zi a lunii și ține numărul de luni dorit.

![Linia facturii cu perioada de amânare și butonul Confirmă](images/cva_02_linie_factura.png)

În exemplu, abonamentul costă 1.200 lei plus TVA, pentru 1 decembrie 2026 – 28 februarie 2027.

## 2. Verificați nota facturii

- Deschideți pagina **Elemente jurnal**.

Nota facturii este cea obișnuită: 628 și 4426 în debit, 401 în credit. TVA nu se repartizează pe luni. La TVA la încasare apare 4428 în loc de 4426.

![Nota facturii în pagina Elemente jurnal și butonul Înregistrări de amânare](images/cva_03_elemente_jurnal.png)

## 3. Verificați notele de amânare

- Pe factura postată, apăsați **Înregistrări de amânare**.

Odoo afișează toate notele generate:

| Moment | Debit | Credit | Sumă |
|---|---|---|---|
| La data facturii (postată) | 4711 | 628 | 1.200 lei |
| La sfârșitul fiecărei luni | 628 | 4711 | 400 lei |

Notele cu data de azi sau din trecut sunt postate. **Intrare ciornă** înseamnă o cheltuială viitoare. Odoo verifică zilnic și postează notele ajunse la dată.

Dacă o notă rămâne în ciornă după data ei, apăsați **Postează** în dreptul notei. Nu postați notele lunilor viitoare.

![Notele de amânare: 1.200 lei pe 4711 la data facturii, 400 lei recunoscuți în decembrie și două note în ciornă, cu butonul Postează](images/cva_04_inregistrari_amanare.png)

## 4. Consultați raportul de cheltuieli amânate

- Deschideți **Contabilitate → Examinare → Înregistrări de regularizare → Cheltuieli reportate**.
- Selectați luna din butonul cu data.

Coloana **Total** arată suma amânată, **Recunoscut** arată partea trecută pe cheltuieli, iar **Mai târziu** arată partea rămasă. Titlul raportului este **Cheltuială reportată**.

![Raportul pentru decembrie 2026: 400 lei recunoscut, 800 lei rămas](images/cva_05_raport_cheltuieli.png)

## 5. Înregistrați veniturile în avans

Pașii sunt aceiași pentru o factură client.

- Deschideți **Contabilitate → Clienți → Facturi** și apăsați **Nou(ă)**.
- În **Cont**, lăsați contul real de venituri, de exemplu 704. Nu puneți 4721.
- Bifați coloana **Dată amânată**, completați perioada și apăsați **Confirmă**.

În exemplu, factura este de 900 lei plus TVA, pe 3 luni.

| Moment | Debit | Credit | Sumă |
|---|---|---|---|
| Factura | 4111 | 704, 4427 | 1.089 lei |
| La data facturii (amânare) | 704 | 4721 | 900 lei |
| La sfârșitul fiecărei luni | 4721 | 704 | 300 lei |

Rulajele conturilor 628 și 704 cresc din cauza notelor de amânare. Soldul lunii este corect.

Raportul pentru venituri este **Venituri reportate**, în același loc.

![Factura client cu perioada de amânare și butonul Înregistrări de amânare](images/cva_06_factura_client.png)

## 6. Cheltuială în avans fără factură

Pentru o poliță primită ca bon, selectați **Bon** pe factura furnizorului. Folosiți același cont real de cheltuieli și aceeași coloană **Dată amânată**. Plătiți apoi documentul cu **Plătește**. Atașați polița și dovada plății. Prima de asigurare nu are TVA.

## 7. Cheltuială în avans direct din extras

Pentru plăți repetate, folosiți un model de reconciliere. Faceți câte un model pentru fiecare cont și perioadă. Folosiți modelul numai dacă aveți documentul justificativ, de exemplu polița. Dacă furnizorul emite factură, înregistrați factura.

- Pe cardul băncii, din meniul cu trei puncte, apăsați **Modele**.
- Apăsați **Nou(ă)** și completați **Nume**. În **Elemente corespondente**, apăsați **Adăugă o linie** și selectați contul de cheltuială, de exemplu 613.
- La **Tip valoare** selectați **Procentaj de sold**, iar la **Valoare** scrieți 100.
- Completați **Eticheta**.
- Completați **Amânare (luni)** și selectați **Amânarea începe**: **Luna plății** sau **Luna următoare**.

Condițiile modelului sunt descrise în [Modele de reconciliere](modele-de-reconciliere.md).

![Modelul RCA trimestrial, cu coloanele Amânare (luni) și Amânarea începe](images/cva_07_model_reconciliere.png)

- În **Potrivire bancă**, pe tranzacție, apăsați cele trei puncte și alegeți modelul.

![Meniul tranzacției, cu modelul RCA trimestrial](images/cva_08_alegere_model.png)

Pentru o poliță de 1.500 lei pe 3 luni, Odoo face:

- plata: 613 = 5121, 1.500 lei;
- amânarea: 4711 = 613, 1.500 lei;
- recunoașterea lunară: 613 = 4711, câte 500 lei.

## 8. Anulați o amânare din extras

- În **Potrivire bancă**, apăsați săgeata de anulare de lângă contul tranzacției reconciliate.

Odoo șterge notele din ciornă și stornează nota de amânare deja postată. Aplicați apoi din nou modelul corect.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Înregistrări de amânare** nu apare. | Verificați perioada pe linie și că linia este pe un cont de cheltuieli sau venituri. |
| Perioada a început în luni trecute ale anului curent. | Lunile trecute rămân pe cheltuială sau pe venit, în luna facturii. Prin 4711 sau 4721 trec numai lunile următoare. |
| Perioada cheltuielii a început în anul anterior. | Dacă anul anterior nu este blocat, Odoo înregistrează partea lui pe 31 decembrie, prin 408. După confirmare, refaceți impozitul pe profit și închiderea pe 121 pentru anul anterior. |
| Trebuie alt cont pe o contrapartidă amânată din extras. | Anulați reconcilierea și aplicați modelul potrivit. |
| Notele lunare rămân în ciornă după data lor. | Odoo le verifică o dată pe zi. Le puteți posta din listă. |
| Mesajul „Setați jurnalul de amânare în setările contabilității.” | Alegeți în setări un jurnal de operațiuni diverse. |
| Metoda **Manual și grupat**: tranzacția este deja într-o notă grupată. | Stornați întâi nota grupată din raport, apoi modificați tranzacția. Stornarea afectează toate documentele din grup. |
| O încasare în avans din extras, pentru o operațiune cu TVA. | Emiteți factura de avans (419, cu TVA) cel târziu pe 15 ale lunii următoare. Modelul amână numai cheltuieli. |
| Perioada depășește un an. | Verificați separarea pe 4712 sau 4722. |

**Proces:** CB023
