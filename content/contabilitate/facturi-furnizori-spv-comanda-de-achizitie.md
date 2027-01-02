# Facturi din SPV și comanda de achiziție

Pentru produsele care intră în stoc, factura din SPV trece prin comanda de achiziție și prin recepție. Aici legați mesajul de comandă și creați factura.

## Înainte de a începe

- Aplicațiile **Achiziții** și **Inventar** sunt instalate.
- Produsele există în Odoo, ideal cu codul furnizorului sau codul de bare.
- Dacă firma folosește importul facturii pe comandă, citiți și [Importul facturii pe comanda de achiziție](importul-facturii-pe-comanda-de-achizitie.md). Acolo comanda se completează din factură.
- Mesajul este descărcat. Vedeți [Gestionare facturi furnizori prin Mesaje SPV](gestionare-facturi-furnizori-prin-mesaje-spv.md).
- Deschideți mesajul în formularul complet. Acolo sunt butoanele pentru comandă.

## 1. Găsiți comanda

- Apăsați **Găsește Comanda**.

Odoo folosește **Referință achiziție**, dacă furnizorul a trecut-o în XML. Altfel folosește numărul facturii, din **Referință**. Caută între comenzile furnizorului care nu sunt facturate complet.

Valoarea poate fi egală cu **Referință furnizor**, cu numărul comenzii sau cu documentul sursă. Dacă are doar cifre, se potrivește și cu cifrele din numărul comenzii.

Odoo leagă comanda de mesaj și o deschide. În istoricul comenzii apare o notă cu fișierul XML.

![Comanda găsită, cu nota și fișierul XML în istoric](images/fsp_10_comanda_gasita.png)

## 2. Selectați comanda manual

Dacă Odoo nu găsește comanda, afișează mesajul **Nu a fost găsită nicio comandă de achiziție după referința**.

- Pe mesaj, deschideți lista din câmpul **Comandă de achiziție**.
- Selectați comanda. Dacă nu o vedeți, apăsați **Caută mai mult ...**.
- Salvați.

![Lista de comenzi din câmpul Comandă de achiziție](images/fsp_13_alegere_comanda.png)

## 3. Creați comanda, dacă nu există

- Verificați câmpul **Partener**. Dacă furnizorul este nou, creați întâi contactul în acest câmp.
- Apăsați **Creează Comanda**.

Odoo caută întâi o comandă. Dacă nu găsește, creează o cerere de ofertă cu furnizorul și cu **Referință furnizor**. Atașează XML-ul. Fără importul facturii pe comandă, nu adaugă linii.

![Comanda nouă, fără linii, cu fișierul XML în istoric](images/fsp_14_comanda_noua.png)

- Adăugați produsele, cu cantitățile și prețurile din factură.
- Apăsați **Confirmă comanda**.

## 4. Recepționați marfa

:::{important}
Recepționați marfa înainte de a crea factura. Altfel factura nu se leagă de comandă, nici după recepție.
:::

- Pe comandă, apăsați **Primire**.
- Verificați cantitățile primite și apăsați **Validează**.

![Recepția pregătită pentru validare](images/fsp_11_receptie.png)

## 5. Creați factura din mesaj

- Reveniți la mesaj și apăsați **Creează factură**.
- Apăsați butonul **Factură** de pe mesaj.

Odoo leagă factura de comandă. Pe factură apar butonul **Achiziții** și liniile comenzii.

![Factura ciornă legată de comanda de achiziție](images/fsp_12_factura_legata.png)

- Verificați cantitățile, prețurile și totalul.
- Verificați coloanele **Cont** și **Taxe**. Contul vine din categoria produsului.

:::{important}
Nu apăsați **Încarcă factură** pe comandă pentru aceeași factură, ca să nu o înregistrați de două ori.
:::

## 6. Confirmați factura și închideți mesajul

- Pe factură, apăsați **Confirmă**.
- Deschideți mesajul și apăsați **Găsește factură**.

Mesajul trece în starea **Efectuat**.

## 7. Legați o factură rămasă fără comandă

Folosiți acest pas dacă ați creat factura înainte de recepție.

- Validați recepția.
- Pe factura ciornă, apăsați **Potrivire achiziții**.
- Selectați liniile facturii și liniile aceleiași comenzi. Nu selectați liniile altor comenzi.
- Apăsați **Potrivire**.
- Pe factură, verificați butonul **Achiziții**, liniile și totalul.

:::{important}
Nu selectați toată lista. Odoo adaugă atunci pe factură liniile tuturor comenzilor selectate.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura ciornă nu are butonul **Achiziții**. | Validați recepția, apoi legați factura cu **Potrivire achiziții**, ca la pasul 7. |
| Numai o parte din linii s-au legat de comandă. | Comparați prețurile și produsele din comandă cu factura. Dacă factura este corectă, corectați comanda, apoi legați liniile rămase ca la pasul 7. Dacă factura este greșită, cereți furnizorului corectarea. |
| Ați primit marfa, dar factura nu a sosit până la sfârșitul lunii. | Anunțați contabilul înainte de închiderea lunii. Recepția nu creează întotdeauna singură nota contabilă. |
| Factura a sosit, dar marfa nu a ajuns până la sfârșitul lunii. | Nu validați recepția. Anunțați contabilul înainte de închiderea lunii. |
| Factura conține doar o parte din cantitate. | Confirmați factura. Comanda rămâne de facturat pentru rest. |
| Apare mesajul **Nu există un partener setat pe mesaj**. | Completați câmpul **Partener** și apăsați din nou **Creează Comanda**. |
| Apare un mesaj că comanda este **deja facturată complet**. | Verificați dacă factura din mesaj este un duplicat. |

**Proces:** CB003
