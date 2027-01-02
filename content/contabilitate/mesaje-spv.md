# Mesaje SPV

În **Mesaje SPV** vedeți ce primește și ce trimite firma prin SPV. De aici descărcați fișierele și legați mesajele de facturile din Odoo.

## Înainte de a începe

- Administratorul a configurat tokenul ANAF.
- Aveți dreptul **Meniuri** al localizării românești, ca să vedeți meniul **SPV**.
- Butoanele de lucru cer drepturi de contabil.

## 1. Deschideți mesajele

- Deschideți **Contabilitate → Contabilitate → SPV → Mesaje SPV**.

Dacă firma folosește vederea împărțită, mesajele apar ca niște carduri.

- Apăsați pe un card. În dreapta apar partenerul, totalul, butoanele și factura citită din XML.
- Ca să deschideți formularul complet, apăsați săgeata spre exterior din panou.

![Carduri de mesaje SPV în stânga și factura mesajului selectat în dreapta](images/spv_01_vedere_impartita.png)

Vederea împărțită se deschide cu filtrul **Facturi achiziție**. Ca să vedeți și facturile trimise și erorile, ștergeți filtrul din bara de căutare.

Pe ecrane înguste, un click deschide direct formularul.

## 2. Aduceți mesajele noi

- În listă, apăsați **Actualizare**.

Odoo aduce lista mesajelor din ultimele zile, cel mult 60. Un mesaj nou are starea **Ciornă**. Odoo face această actualizare și automat, o dată pe zi.

Ultima sincronizare reușită apare în setările **E-Factura România**, la **Ultima sincronizare a mesajelor SPV**. Acolo administratorul modifică și numărul de zile. Dacă sincronizarea automată eșuează, contabilii-șefi și administratorii primesc o notificare.

:::{important}
Mesajele se pot descărca timp de 60 de zile. După aceea, ANAF le arhivează și le eliberează numai la cerere. Verificați data ultimei sincronizări.
:::

## 3. Citiți lista

- Apăsați pictograma de listă din dreapta sus.

![Lista mesajelor SPV cu referință, tip, date, sume, factură și stare](images/spv_02_lista.png)

- **Referință** este numărul facturii.
- **Tip** arată dacă este factură de achiziție, de vânzare, cu bon, mesaj sau eroare.
- **Denumire partener** vine din XML. Se vede și când partenerul nu există în Odoo.
- **Factură** se completează după ce mesajul este legat de o factură.

| Stare | Ce înseamnă |
|---|---|
| **Ciornă** | Arhiva nu este descărcată. |
| **Descărcat** | Aveți arhiva și datele facturii. |
| **Factură** | Mesajul este legat de o factură în ciornă. |
| **Efectuat** | Factura legată este confirmată. |
| **Eroare** | Descărcarea a eșuat. |

## 4. Descărcați arhiva

- Deschideți un mesaj în starea **Ciornă**.
- Apăsați **Descarcă**.

![Formularul unui mesaj în starea Ciornă, cu butonul Descarcă](images/spv_03_descarca.png)

Odoo completează referința, datele și sumele, iar starea devine **Descărcat**. Odoo descarcă arhivele și automat. După 3 încercări eșuate într-o zi, mesajul trece în **Eroare**, iar Odoo reîncearcă a doua zi.

## 5. Găsiți factura

- Apăsați **Găsește factură**.

![Mesaj legat de factura de furnizor, cu starea Efectuat și butonul Factură](images/spv_04_factura_gasita.png)

Odoo caută factura firmei după datele SPV sau după referință. Dacă o găsește, o leagă de mesaj și completează **Factură**. Dacă nu o găsește, mesajul rămâne neschimbat.

Ca să creați factura de furnizor, vedeți [Gestionare facturi furnizori prin Mesaje SPV](gestionare-facturi-furnizori-prin-mesaje-spv.md).

## 6. Descărcați fișierele

| Buton | Ce primiți |
|---|---|
| **ZIP** | Arhiva cu XML-ul și sigiliul electronic al Ministerului Finanțelor. Aceasta este factura originală. |
| **XML** | Fișierul XML al facturii. |
| **PDF ANAF** | PDF generat de serviciul ANAF. |
| **PDF** | PDF-ul pus de furnizor în XML. |

În formular, **PDF** afișează un mesaj dacă XML-ul nu conține PDF. În panou și în listă, pictograma PDF cere atunci PDF-ul de la ANAF.

## 7. Lucrați cu mai multe mesaje

- Filtrați lista, de exemplu cu **Ciornă**, **Facturi achiziție** sau **Necontabilizate**.
- Selectați mesajele.
- Apăsați **Descarcă**, **Găsește factură** sau **Arată factură**.

![Toate mesajele selectate, cu butoanele de grup deasupra listei](images/spv_05_lucru_in_grup.png)

Dacă firma folosește exportul arhivelor, deschideți **Acțiuni → Exporta atasamente**. Selectați ce descărcați și gruparea după codul fiscal, apoi apăsați **Aplica**. Un utilizator fără drepturi de administrator apasă întâi **Găsește factură**.

![Meniul Acțiuni cu opțiunea Exporta atasamente](images/spv_06_exporta_atasamente.png)

## 8. Tratați mesajele de eroare

Un mesaj de tip **Eroare** arată că ANAF a respins o factură trimisă de firmă.

- Ștergeți filtrul **Facturi achiziție** și selectați filtrul **Erori**.
- Deschideți mesajul și citiți câmpul **Eroare**. Dacă este gol, apăsați întâi **Descarcă**.
- Apăsați **Găsește factură**.

Pentru mai multe erori, selectați mesajele, apăsați **Găsește factură**, apoi **Arată factură**. Corectați facturile și trimiteți-le în lot.

![Mesaj de eroare legat de factura respinsă, cu textul erorii ANAF](images/spv_07_eroare.png)

:::{warning}
Pe factura găsită, Odoo șterge fișierele XML și PDF și golește starea de e-Factura. Corectați factura imediat, deoarece trimiterea automată o poate trimite din nou.
:::

Apoi trimiteți factura, ca în articolul [E-factura clienți](e-factura-clienti.md). La fiecare **Actualizare**, Odoo șterge mesajele de eroare și le aduce din nou în **Ciornă**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Furnizorul nu există în Odoo. | Nu creați nimic acum. Odoo îl creează odată cu factura. |
| **Găsește factură** nu găsește factura. | Verificați numărul de pe factura din Odoo. |
| Firma verifică facturile primite înainte de înregistrare. | Folosiți butoanele **Acceptă** și **Respinge** pe mesajele de achiziție. **Respinge** nu anunță furnizorul și nu returnează factura în SPV. Cereți furnizorului corectarea. |

**Proces:** CB002
